import requests
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QMessageBox







telaIni= QWidget()
telaIni.setWindowTitle('Conheça o mundo')
telaIni.setGeometry(100,100,100,100)

textoRotolu=QLabel("País: ",telaIni)
textoRotolu.move(30,40)

caixaTexto=QLineEdit()
caixaTexto.move(60,80)
caixaTexto.setFixedWidth(100)


botaoBuscar=QPushButton('Buscar informacoes do pais')
botaoBuscar.move(50,50)