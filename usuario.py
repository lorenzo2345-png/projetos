import sys
from PyQt5.QtWidgets import QApplication,QWidget,QLabel,QPushButton,QLineEdit,QMessageBox




def validaCampos():
    usuario=caixaTextoUsuario.text()
    senha=caixatextosenha.text()
    if usuario==''or senha=='':
        QMessageBox.critical(telalogin,'Atençao','todos os campos devem ser preenchidos')
    else:
        Validarusuario(usuario,senha)


def Validarusuario(usuario,senha):
    if usuario=="lorenzo maioral" and senha=="famoso tres capas":
        QMessageBox.information(telalogin,"sucesso", f"bem-vindo senhor  {usuario}")
    else:
        limparCampos()
        QMessageBox.warning (telalogin,'falha no login',"usuario ou senha invalido")


def limparCampos ():
    caixaTextoUsuario.clear()
    caixatextosenha.clear() 
    caixaTextoUsuario.setFocus()

 
app= QApplication(sys.argv)


#janela
telalogin=QWidget()
telalogin.setWindowTitle("login")
telalogin.setGeometry(100,100,300,200)



#rotulo usuario e senha
textoRotuloUsuario=QLabel('usuario:',telalogin)
textoRotuloUsuario.move(80,30)

textoRotulosenha=QLabel('senha:',telalogin)
textoRotulosenha.move(80,80)


caixaTextoUsuario=QLineEdit(telalogin)
caixaTextoUsuario.move(80,50)

caixatextosenha=QLineEdit(telalogin)
caixatextosenha.setEchoMode(QLineEdit.Password)
caixatextosenha.move(80,100)


botao=QPushButton("entrar",telalogin)
botao.move(102,140)

botao.clicked.connect(validaCampos)



telalogin.show()

sys.exit(app.exec_())
