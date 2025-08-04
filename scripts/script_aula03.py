# Dados vetoriais

path = r"C:\Users\Túlio\Documents\Processo - TerraLab\atividade-pratica-sprint-2-pyqgis\dados"
# os.getcwd() + r"\Documents\Processo - TerraLab\atividade-pratica-sprint-2-pyqgis\dados" # Pega o ultimo caminho de onde esta os arquivos

# Abrindo uma camada vetorial
path_layer = path + r"\aeroportos.shp"
#print(path_layer)
layer = QgsVectorLayer(path_layer, "Aeropostos", "ogr")
print(layer)

# Primeira maneira de adicionar camada no canvas
#QgsProject.instance().addMapLayer(layer)
# Segunda maneira de adicionar camada no canvas
layer = iface.addVectorLayer(path_layer, "Aeropostos", "ogr")
