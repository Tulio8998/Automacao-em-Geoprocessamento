# Dados vetoriais

path = r"C:\Users\Túlio\Documents\Processo - TerraLab\atividade-pratica-sprint-2-pyqgis\dados"
# os.getcwd() + r"\Documents\Processo - TerraLab\atividade-pratica-sprint-2-pyqgis\dados" # Pega o ultimo caminho de onde esta os arquivos

# C:\Users\Túlio\Documents\Processo - TerraLab\atividade-pratica-sprint-2-pyqgis\dados

for root, directory, files in os.walk(path):
    for file in files:
        if file.endswith(".shp"):
            path_vector = os.path.join(path, file)
            layer = QgsVectorLayer(path_vector, file[0:-4],"ogr")
            QgsProject.instance().addMapLayer(layer)