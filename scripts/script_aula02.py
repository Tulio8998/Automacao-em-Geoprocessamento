# https://qgis.org/pyqgis/master/core/
# Project do QGIS

# PASSOS:
# 1. Criar uma instancia do projeto
# 2. Identificar o caminho do projeto
# 3. Usar funcao para leitura do projeto
# 4. Salva o projeto

# 1.
project = QgsProject.instance() # Instancia o projeto vazio

# 2.
# C:\Users\Túlio\Documents\Processo - TerraLab\atividade-pratica-sprint-2-pyqgis\dados\dados_sig.qgs

# 3.
project.read(r"C:\Users\Túlio\Documents\Processo - TerraLab\atividade-pratica-sprint-2-pyqgis\dados\dados_sig.qgs")
print(project.fileName()) # Caminho completo com nome do arquivo .qgs

print(project.absolutePath()) # Retorna o caminho absoluto completo para a pasta do projeto
print(project.absolutePath()) # Retorna o caminho absoluto completo para o arquivo do projeto
print(project.backgroundColor()) # Retorna a cor de fundo padrão usada pelas telas de mapa padrão
print(project.crs()) # Retorna o sistema de referencia nativo do projeto

project.write(r"C:\Users\Túlio\Documents\Processo - TerraLab\atividade-pratica-sprint-2-pyqgis\dados\dados_sig.qgs")

project.setBackgroundColor(QColor(51, 153, 255)) # Modifica a cor de fundo do projeto

project.count() # Mostra a quantidade de camadas do projeto

project.crs()
project.setCrs(QgsCoordinateReferenceSystem("EPSG:4674")) # Configura o Crs do projeto

project.title() # Identifica o titulo do projeto
project.setTitle("Curso PyGIS") # Modifica o nome do projeto(AVISO: projeto tem que esta salvo primeiro)
project.title()

project.ellipsoid() # Identifica ellipsoid

project.lastModified() # Identifica a ultima alteracao