# Medidas a partir de campos geometricos

path = r"C:\Users\Túlio\Documents\Processo - TerraLab\atividade-pratica-sprint-2-pyqgis\dados"

for root, directory, files in os.walk(path):
    for file in files:
        if file.endswith(".shp"):
            path_vector = os.path.join(path, file)
            layer = QgsVectorLayer(path_vector, file[0:-4],"ogr")
            QgsProject.instance().addMapLayer(layer)


aeroportos = QgsProject.instance().mapLayersByName("aeroportos")[0]
municipios = QgsProject.instance().mapLayersByName("municipios")[0]
rodovias = QgsProject.instance().mapLayersByName("rodovias")[0]


# Sem dados metricos
count = 0
for feature in municipios.getFeatures():
    if count < 5:
        municipio = feature["municipio"]
        geom = feature.geometry()
        area = geom.area()
        perimeter = geom.length()
        print(municipio)
        print("Area: ", area)
        print("Perimetro: ", perimeter)
        count += 1
    else:
        break
        

# Com dados metricos
d = QgsDistanceArea()
d.setEllipsoid("WGS84")

count = 0
for feature in municipios.getFeatures():
    if count < 5:
        municipio = feature["municipio"]
        geom = feature.geometry()
        area = d.measureArea(geom)
        areakm2 = d.convertAreaMeasurement(area, QgsUnitTypes.AreaSquareKilometers)
        perimeter = d.measurePerimeter(geom)
        print(municipio)
        print("Area(m2): ", area)
        print("Area(km2): ", areakm2)
        print("Perimetro(m): ", perimeter)
        count += 1
    else:
        break
        
# Distancia entre pontos
aeroportos.selectByExpression("FID_1 in (2411,2425)", QgsVectorLayer.SetSelection)
selected = aeroportos.selectedFeatures()

d = QgsDistanceArea()
d.setEllipsoid("WGS84")

pontos = []
for feature in selected:
    municipio = feature["nm_municip"]
    geom = feature.geometry()
    pontos.append([municipio, geom.asPoint()])
    
print(pontos)

distancia = d.measureLine(pontos[0][1], pontos[1][1])
print(f'A distancia entre {pontos[0][0]} e {pontos[1][0]} é de {distancia} metros')





        