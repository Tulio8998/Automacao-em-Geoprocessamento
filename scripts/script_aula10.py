import sys
from minhas_funcoes import list_files, open_vector_layers, new_attribute, reproject, create_folder, apply_filter, alerta_aereo
import processing

def create_folder(path): # Cria uma subpasta chamada 'reproject' se ela ainda não existir
    if not os.path.exists(path):
        os.makedirs(path + 'reproject')

def to_geopackge(layer, out_path, selected):
    options = QgsVertorFileWrite.SaveVectorOptions()
    if selected == True:
        options.onlySelectedFeatures = True
    transform_context = QgsProject.instance().transformContext()
    QgsVectorFileWrite.writeAsVectorFormatV2(layer, out_path, transform_context, options)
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

def divide_folders(camadas, camada_base, index):
    base = camadas[camada_base]
    for i in base.uniqueValues(index): # Lista todas as unidades federativas desse arquivo
        spatial = camadas.copy()
        del spatial[camada_base]
        output_path = path + 'result\\' + i
        in_folder = output_path + '\\' + i
        create_folder(output_path)
        apply_filter(base, 'uf', i)
        to_geopackge(base, in_folder, False)
        for camada in spatial:
            nome = camada.split('_')[-1]
            select_location(camadas['31981_aeroportos'], base)
            to_geopackge(camadas['31981_aeroportos'], in_folder + f'_{nome}' , True)
        base.setSubsetString("")


# Inicio da execução

path = "C:\\Users\\Túlio\\Documents\\Processo - TerraLab\\atividade-pratica-sprint-2-pyqgis\\dados\\"
reproject(path, 31981)
camadas = open_vector_layers(path + 'reproject\\', '.shp')
path = "C:\\Users\\Túlio\\Documents\\Processo - TerraLab\\atividade-pratica-sprint-2-pyqgis\\dados\\reproject"
camadas = open_vector_layers(path + 'reproject\\', '.shp')
fix_geomitries(path, camadas)
divide_folders(camadas, '31981_municipios', 4)

for i in camadas:
    print(i)
toiterate = camadas.copy()
del toiterate[camadas['31981_aeroportos']]
print(camadas)