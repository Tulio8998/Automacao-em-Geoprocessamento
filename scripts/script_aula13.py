path = "C:\\Users\\Túlio\\Documents\\Processo - TerraLab\\atividade-pratica-sprint-2-pyqgis\\interpolacao\\inter.gpkg"
layer = iface.addVectorLayer(path, "intepolar", "ogr")
fields = []
for field in layer.fields():
    fields.append(field.name())
print(fields)

count = 0
for field in fields():
    if count >= 5:
        layer = iface.addVectorLayer(path, f"{field}", "ogr")
        heatmap = QgsHeatmapRenderer()
        heatmap.setWeighExpression(f"{fid}")
        ramp = QgsStyle().defaultStyle().colorRamp('Reds')
        heatmap.setColorRamp(ramp)
        heatmap.setRadius(20)
        layer.setRenderer(heatmap)
        layer.triggerRepaint()
    count += 1