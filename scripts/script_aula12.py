path = r"C:\Users\Túlio\Documents\Processo - TerraLab\atividade-pratica-sprint-2-pythonqgis\interpolacao\samples.gpkg"
dir_rasters= "C:\\Users\\Túlio\\Documents\\Processo - TerraLab\\atividade-pratica-sprint-2-pythonqgis\\interpolacao\\result\\"

layer = iface.addVectorLayer(path, "samples", "ogr")

for root, directory, files in os.walk(dir_rasters):
    for file in files:
        if files.endswith('.tif'):
            colname = file.split('.'[0])
            layer.startEditing()
            layer.addAttribute(QgsField(colname, QVariant.Double))
            layer.commitChanges()
    fields = layer.fields()
    layer.startEditing()
    for file in files:
        if file.endswith('.tif'):
            colname = file.split('.')[0]
            index = fields.indexFromName(colname)
            rlayer = QgsRasterLayer(os.path,join(dir_rasters, file))
            for feature in layer.getFeatures():
                id = feature.id()
                geom = feature.geometry()
                values = rlayer.dataProvider().identify(geom.asPoint(), QgsRaster.IdentifyFormatValue)
                print(id, index, values.results()[1])
                layer.changeAttributeValues(id, index, valor)

    layer.commitChanges()