# Informacoes Raster
# Raster = dado geometrico representado por pixels contenco caracteristicas da superficie, como elevacao, temperatura ou uso do solo

path = r"C:\Users\Túlio\Documents\Processo - TerraLab\atividade-pratica-sprint-2-pyqgis\dados\cbers.tif"
# rlayer = QgsRasterLayer(path, "cber")
# QgsProject.instance().addMapLayer(rlayer)
iface.addRasterLayer(path, "cbers") # Mais rapido

rlayer.htmlMetadata() # Obtem o html do Raster
print(rlayer.width(), rlayer.height()) # Obtem as dimensoes do Raster
print(rlayer.extent().toString()) # Obtem a extensao
print(rlayer.rasterType()) # Retorna o tipo de Raster
print(rlayer.bandCount()) # Retorna a quantidade de bandas
print(rlayer.bandName(1)) # Retorna o nome da bandas
print(rlayer.renderer().type()) # Retorna a renderizacao da bandas
