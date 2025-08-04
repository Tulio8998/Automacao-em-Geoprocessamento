# Dados vetoriais
path = r"C:\Users\Túlio\Documents\Processo - TerraLab\atividade-pratica-sprint-2-pyqgis\dados"
path_layer = path + r"\aeroportos.shp"
layer = QgsVectorLayer(path_layer, "Aeropostos", "ogr")
QgsProject.instance().addMapLayer(layer)

print(layer.id()) # Obtem o ID
print(layer.extent()) # Obtem o extent da camada

# # Criar novos atributos na tabela da camada
# layer.startEditing() # Permite a edicao
# layer.addAttribute(QgsField("teste", QVariant.String)) # Faz sua edicao
# layer.commitChanges() # Commita a atualizacao da edicao

# Obter as informacoes de campos
print(layer.fields().names()[3])

# # Deletar campo da tabela de atributos
# layer.startEditing()
# layer.deleteAttribute(14) # O '15' é a posicao do atributo na tabela
# layer.commitChanges()

# Identificas os atributos nos campos da tabela
count = 0
for feature in layer.getFeatures():
    while count < 5:
        print(feature.attributes()[3])
        count += 1
        
# Alterando e atualizando campos
layer.startEditing()
layer.addAttribute(QgsField('y', QVariant.Double))
layer.commitChanges()

layer.startEditing()
for feature in layer.getFeatures():
    id = feature.id()
    y = feature.geometry().asPoint()[1] # [1] acessa o valor da coordenada Y
    attr_value = {15:y} # '15' é campo que sera preenchido dado os valores de Y
    layer.changeAttributeValues(id, attr_value) # Passa o id e o valores a serem inseridos
layer.commitChanges()
    

# Selecao por expressao
layer.selectByExpression("TipoAero = 'Nacional'", QgsVectorLayer.SetSelection)

# Inversao da selecao
layer.invertSelection()

# Adição a selecao
layer.selectByExpression("nome ilike 'N%'", QgsVectorLayer.AddToSelection)

# Remover da selecao
layer.selectByExpression("nome ilike 'N%'", QgsVectorLayer.RemoveFromSelection)

# Criar um objeto com selecao
selection = layer.selectedFeatures()
for feature in selection:
    print(feature.attributes())
    
# Outro metodo para deletar campos
layer.startEditing()
layer.deleteAttributes([14,15])
layer.commitChanges()

# Criar nova coluna do tipo texto
layer.startEditing()
layer.addAttribute(QgsField('executor', QVariant.String, 'text', 255))
layer.commitChanges()


# Atualizando valores na tabela em selecionados
layer.startEditing()
for feature in selection:
    id = feature.id()
    layer.changeAttributeValue(id, 14, 'newmar') # Passa o id, indice e a variavel a sere inserida
layer.commitChanges()

# Remover selecionados
layer.removeSelection()
