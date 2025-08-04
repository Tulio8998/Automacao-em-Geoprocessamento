# Filtro de camadas

path = r"C:\Users\Túlio\Documents\Processo - TerraLab\atividade-pratica-sprint-2-pyqgis\dados"

for root, directory, files in os.walk(path):
    for file in files:
        if file.endswith(".shp"):
            path_vector = os.path.join(path, file)
            layer = QgsVectorLayer(path_vector, file[0:-4],"ogr")
            QgsProject.instance().addMapLayer(layer)
            
municipios = QgsProject.instance().mapLayersByName("municipios")[0]
print(municipios.featureCount())

municipios.setSubsetString("uf = 'MG'") # Se tiver vazio volta a ter os municipos
#municipios.setSubsetString("municipio = 'Nova Era'")
print(municipios.featureCount())

# Exportando arquivo vetorial
options = QgsVectorFileWriter.SaveVectorOptions()
out_path = r"C:\Users\Túlio\Documents\Processo - TerraLab\atividade-pratica-sprint-2-pyqgis\dados\results\municipiospr.gpkg"
transform = QgsProject.instance().transformContext()
QgsVectorFileWriter.writeAsVectorFormatV2(municipios, 
out_path, 
transform, 
options)