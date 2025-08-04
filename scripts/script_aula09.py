# Rampa de cores Raster

raster = r"C:\Users\Túlio\Documents\Processo - TerraLab\atividade-pratica-sprint-2-pyqgis\dados\merge.tif"
rlayer = QgsRasterLayer(raster, "merge")
QgsProject.instance().addMapLayer(rlayer)

QgsProject.instance().addMapLayer(rlayer)

# Criando função de rampa de cores
fcn = QgsColorRampShader()
fcn.setColorRampType(QgsColorRampShader.Interpolated)

# Lista de cores
color_items = [
    QgsColorRampShader.ColorRampItem(0, QColor(255, 0, 0)),
    QgsColorRampShader.ColorRampItem(300, QColor(255, 153, 0)),
    QgsColorRampShader.ColorRampItem(900, QColor(255, 155, 102)),
    QgsColorRampShader.ColorRampItem(1100, QColor(153, 255, 102)),
    QgsColorRampShader.ColorRampItem(1600, QColor(0, 51, 0))
]

fcn.setColorRampItemList(color_items)

# Aplicando o shader
shader = QgsRasterShader()
shader.setRasterShaderFunction(fcn)

renderer = QgsSingleBandPseudoColorRenderer(rlayer.dataProvider(), 1, shader)
rlayer.setRenderer(renderer)
rlayer.triggerRepaint()


# Estatisticas Raster
statistics = rlayer.dataProvider().bandStatistics(1, QgsRasterBandStats.All)# Obtém estatísticas da banda 1

print(statistics.maximumValue)# Valor máximo dos pixels
print(statistics.minimumValue)# Valor mínimo dos pixels
print(statistics.mean)# Média dos valores dos pixels
print(statistics.range)# Diferença entre o valor máximo e mínimo
print(statistics.stdDev)# Desvio padrão dos valores dos pixels
print(statistics.sum)# Soma total dos valores dos pixels
print(statistics.sumOfSquares)# Soma dos quadrados dos valores dos pixels