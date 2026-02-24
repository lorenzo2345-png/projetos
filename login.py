#importando a biblioteca sys
import sys
from PyQt5.QtWidgets import QApplication,QWidget,QLabel,QPushButton,QLineEdit,QMessageBox
app= QApplication(sys.argv)
#função para falar que clicou no botao
def botaoClicado():
    print('Voce clicou no botao')
    QMessageBox.information(janela,"Texto digitado",f'Voce digitou:{caixaTexto.text()}')
#funcao para validar os campos



    






#Tela principal
janela= QWidget()
janela.setWindowTitle("Primeira aplicaçao Fron-end")
janela.setGeometry(50,200,350,150)

textoRotulo=QLabel('clique no botao abaixo',janela)
textoRotulo.move(130,30)

botao=QPushButton('clique aqui',janela)
botao.move(150,70)
botao.clicked.connect(botaoClicado)

caixaTexto=QLineEdit(janela)
caixaTexto.move(130,110)



#apresentar a tela e fazer o loop de eventos
janela.show()
sys.exit(app.exec_())
    