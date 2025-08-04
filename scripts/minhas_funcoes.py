# funcoes - encapsulamento de processos

import os
import processing
from qgis.core import *
from qgis.utils import iface
from PyQt5.QtCore import QVariant

def soma(a,b):
    return a + b
print(soma(1,3))  # ok

def list_files(path, tipo): # Lista arquivos de um tipo específico dentro de um diretório e subdiretórios
    lst = []
    for root, directory, files in os.walk(path):
        for file in files:
            if file.endswith(tipo):
                lst.append(file)
    return lst

def open_vector_layers(path, type): # Abre arquivos vetoriais e retorna um dicionário com as camadas carregadas
    files = list_files(path, type)
    vectors = {}
    for file in files:
        filename = file.split('.')[0]
        print(filename)
        vector = iface.addVectorLayer(path + file, filename, "ogr")
        vectors.update({filename:vector})  
    return vectors

def new_attribute(layer, field_name, type): # Adiciona um novo atributo (campo) à camada vetorial
    if type == 1:
        field_type = QVariant.String
    elif type == 2:
        field_type = QVariant.Int
    else:
        field_type = QVariant.Double
    layer.startEditing()
    layer.addAttribute(QgsField(field_name, field_type))
    layer.commitChanges()
    return
    
def create_folder(path): # Cria uma subpasta chamada 'reproject' se ela ainda não existir
    if not os.path.exists(path + 'reproject'):
        os.makedirs(path + 'reproject')

def reproject(path, epsg): # Reprojeta todos os arquivos .shp do diretório para o EPSG especificado
    create_folder(path)
    for shape in list_files(path, '.shp'):
        input_path = path + shape
        out_path = path + '\\reproject\\' + str(epsg) + '_' + shape
        processing.run("native:reprojectlayer",
                    {
                    'INPUT': input_path,
                    'TARGET_CRS': QgsCoordinateReferenceSystem(f'EPSG:{epsg}'),
                    'OUTPUT': out_path
                    })
    return

def apply_filter(layer, field, param):
    return layer.setSubsetString(f"{field} = '{param}'")

def alerta_aereo(layer, param, path, field, state):
    apply_filter(layer, field, state)
    if param == 'seca':
        buffer = 200
    elif param == 'chuva':
        buffer = 1000
    else:
        buffer = 3000
    processing.run("native:buffer", 
        {
            'INPUT': layer,
            'DISTANCE': buffer,
            'SEGMENTS': 5,
            'END_CAP_STYLE': 0,
            'JOIN_STYLE': 0,
            'MITER_LIMIT': 2,
            'DISSOLVE': True,
            'SEPARATE_DISJOINT': False,
            'OUTPUT': path + f'buffer_{param}.shp'
        })
    iface.addVectorLayer(path + f'buffer_{param}.shp', "analise", "ogr")
    return
