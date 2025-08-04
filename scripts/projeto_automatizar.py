import os
import sys
sys.path.insert(0, os.path.join("C:\\Users\\Túlio\\Documents\\Processo - TerraLab\\atividade-pratica-sprint-2-pyqgis\\scripts\\"))

from minhas_funcoes import list_files, open_vector_layers, new_attribute, reproject, create_folder, apply_filter, alerta_aereo
import processing


# path = "C:\\Users\\Túlio\\Documents\\Processo - TerraLab\\atividade-pratica-sprint-2-pyqgis\\dados\\"
# camadas = open_vector_layers(path, 'shp')
# new_attribute(camadas['municipios'], 'area_nova', 3)


path = "C:\\Users\\Túlio\\Documents\\Processo - TerraLab\\atividade-pratica-sprint-2-pyqgis\\dados\\"
reproject(path, 31981)
camadas = open_vector_layers(path + 'reproject\\', '.shp')

alerta_aereo(camadas['31981_aeroportos'], 'tempestade', path + 'reproject\\', 'uf', 'PR ')


def create_folder(path): # Cria uma subpasta chamada 'reproject' se ela ainda não existir
    if not os.path.exists(path):
        os.makedirs(path + 'reproject')

def to_geopackge(layer, out_paht, selected):
    options = QgsVertorFileWrite.SaveVectorOptions()
    if selected == True:
        options.onlySelectedFeatures = True
    transform_context = QgsProject.instance().transformContext()
    QgsVectorFileWrite.writeAsVectorFormatV2(layer, out_paht, transform_context, options)
    return

def apply_filter(layer, field, param):
    return layer.setSubsetString(f"{field} = '{param}'")

def fix_geomitries(input_path, camadas):
    for camada in camadas:
        input_path = path + camada + '.shp'
        processing.run("native:fixgeometries")# ...
        #aula 32
    return

def select_location():
    processing.run("native:selectbylocation")# ...
    #aula 32
    return

path = "C:\\Users\\Túlio\\Documents\\Processo - TerraLab\\atividade-pratica-sprint-2-pyqgis\\dados\\reproject"
camadas = open_vector_layers(path + 'reproject\\', '.shp')
fix_geomitries(path, camadas)

for i in camadas['31981_municipios'].uniqueValues(4): # Lista todas as unidades federativas desse arquivo
    output_path = path + 'result\\' + i
    create_folder(output_path)
    apply_filter(camadas['31981_municipios'], 'uf', i)
    filename = i
    out_path = output_path + '\\' + i
    to_geopackge(camadas['31981_municipios'], filename, out_path, False)
    select_location(camadas['31981_aeroportos'], camadas['31981_municipios'])
    to_geopackge(camadas['31981_municipios'],'aeroportos', out_path + '_aeroportos', True)
    camadas['31981_municipios'].setSubsetString("")

