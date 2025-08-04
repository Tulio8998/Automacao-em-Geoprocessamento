path = r"C:\Users\Túlio\Documents\Processo - TerraLab\atividade-pratica-sprint-2-pythonqgis\interpolacao\inter.gpkg"
output_path = "C:\\Users\\Túlio\\Documents\\Processo - TerraLab\\atividade-pratica-sprint-2-pythonqgis\\interpolacao\\result\\"
layer = iface.addVectorLayer(path, "interpolar", "ogr")
bounding = layer.extent()
extend = f'{bounding.xMinimum()}, {bounding.xMaximum()}, {bounding.xMinimum()}, {bounding.xMaximum()}'

list_fields = []
for field in layer.fields():
    list_fields.append(field.name())

count = 0 
for field in list_fields:
    if count >= 5:
        processing.run("qgis:idwinterpolation",
            {'DISTANCE_COEFFICIENT' : 2,
            'EXTENT' : f'{extend} [EPSG:31982]',
            'INTERPOLATION_DATA' : f'{path}::~::0::~::{count}::~::0' ,
            'OUTPUT' : f'{output_path}{field}.tif', 
            'PIXEL_SIZE' : 10 })
    count += 1