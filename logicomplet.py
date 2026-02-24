import sys
import requests
from PyQt5.QtWidgets import QApplication,QWidget,QLabel,QPushButton,QLineEdit,QMessageBox
app=QApplication(sys.argv)

def botaoclicado():
    print('Voce clicou no botao')
 
def validarCampos():
    nome= caixaTextoNome.text()
    cpf=caixaTextoCPF.text()
    logradouro=textoRotuloCEP.text()
    bairro=textoRotuloBairro.text()
    complemento=textoRotulocomplemento.text()    
    dataNasc=caixaTextoDataNasc.text()
    nomeMae=caixaTextoNomeMae.text()
    rg=caixaTextoRG.text()
    
    if nome == "" or cpf == '' or logradouro == "" or   bairro == '' or complemento == '' or dataNasc == '' or nomeMae == '' or rg == '':
           QMessageBox.critical(telacomplet, "Atenção", "Preencha todos os campos")
    else:
         QMessageBox.information(telacomplet, "Campos preenchidos", "Todos os campos foram preenchidos corretamente")


def LimparCampos():
   caixaTextoNome.clear()
   caixaTextoCPF.clear()
   textoRotuloCEP.clear()
   textoRotuloBairro.clear()
   textoRotulocomplemento.clear()
   caixaTextoDataNasc.clear()
   caixaTextoNomeMae.clear()
   caixaTextoRG.clear()


def Validarcad():
   nome= caixaTextoNome.text()
   cpf=caixaTextoCPF.text()
   logradouro=textoRotuloCEP.text()
   numero=caixaTextoRua.text()
   bairro=textoRotuloBairro.text()
   complemento=textoRotulocomplemento.text()    
   dataNasc=caixaTextoDataNasc.text()
   nomeMae=caixaTextoNomeMae.text()
   rg=caixaTextoRG.text()
    
   if nome == "" or cpf == '' or logradouro == "" or numero == '' or bairro == '' or complemento == '' or dataNasc == '' or nomeMae == '' or rg == '':
         QMessageBox.critical(telacomplet, "Atenção", "Preencha todos os campos")
   else:
         QMessageBox.information(telacomplet,'Bem vindo',"cadastrado com sucesso")



def validaCampos():
    codigoCep = caixaTextoCEP.text().strip()

    if codigoCep == '':
        QMessageBox.critical(telacomplet, "Atenção", "CEP precisa ser informado, verifique.")
        caixaTextoCEP.setFocus()
    else:
        tratarCEP(codigoCep)



import requests
from PyQt5.QtWidgets import QMessageBox

def tratarCEP(codigoCep):
    url = f'https://viacep.com.br/ws/{codigoCep}/json/'

    try:
        response = requests.get(url)

        if response.status_code == 200:
            dados = response.json()

            if dados.get("erro") == True:
                QMessageBox.critical(telacomplet, "Erro", "CEP não encontrado na base de dados do ViaCEP.")
            else:
                caixaTextoRua.setText(dados.get('logradouro', ''))
                caixaTextoBairro.setText(dados.get('bairro', ''))
                caixaTextoCidade.setText(dados.get('localidade', ''))
                caixaTextoUF.setText(dados.get('uf', ''))
                QMessageBox.information(telacomplet, 'Consulta de CEP', "Endereço encontrado com sucesso!")
        else:
            QMessageBox.critical(telacomplet, "Erro na requisição", f"Código de status: {response.status_code}")

    except Exception as e:
        QMessageBox.critical(telacomplet, "Erro inesperado", f"Ocorreu um erro: {str(e)}")








telacomplet=QWidget()
telacomplet.setWindowTitle('Cadastre-se')
telacomplet.setGeometry(200, 200, 550, 480)

textorotulonome=QLabel("Nome completo: ",telacomplet)
textorotulonome.move(30, 30)

textorotuloCPF=QLabel("CPF: ",telacomplet)
textorotuloCPF.move(30, 70)

textoRotulodataNacs=QLabel("Data de nascimento :", telacomplet)
textoRotulodataNacs.move(30,310)

textoRotuloCEP = QLabel("CEP:", telacomplet)
textoRotuloCEP.move(30, 110)

textoRotuloRua = QLabel('Rua:', telacomplet)
textoRotuloRua.move(30, 150)

textoRotuloBairro = QLabel("Bairro:", telacomplet)
textoRotuloBairro.move(30, 190)

textoRotuloCidade = QLabel("Cidade:", telacomplet)
textoRotuloCidade.move(30, 230)

textoRotuloUF = QLabel("UF:", telacomplet)
textoRotuloUF.move(300, 230)

textoRotuloRG=QLabel("RG :",telacomplet)
textoRotuloRG.move(30,350)

textoRotulonomeMae=QLabel('Nome da mãe:',telacomplet)
textoRotulonomeMae.move(30,390)

textoRotulocomplemento = QLabel("complemento:",telacomplet)
textoRotulocomplemento.move(30,270)











caixaTextoNome = QLineEdit(telacomplet)
caixaTextoNome.move(150, 30)
caixaTextoNome.setFixedWidth(350)

caixaTextoCPF = QLineEdit(telacomplet)
caixaTextoCPF.move(150, 70)
caixaTextoCPF.setFixedWidth(200)

caixaTextoCEP = QLineEdit(telacomplet)
caixaTextoCEP.move(150, 110)
caixaTextoCEP.setFixedWidth(100)
caixaTextoCEP.setInputMask('00000-000')

caixaTextoRua = QLineEdit(telacomplet)
caixaTextoRua.move(150, 150)
caixaTextoRua.setFixedWidth(350)
caixaTextoRua.setEnabled(False)

caixaTextoBairro = QLineEdit(telacomplet)
caixaTextoBairro.move(150, 190)
caixaTextoBairro.setFixedWidth(200)
caixaTextoBairro.setEnabled(False)

caixaTextoCidade = QLineEdit(telacomplet)
caixaTextoCidade.move(150, 230)
caixaTextoCidade.setFixedWidth(130)
caixaTextoCidade.setEnabled(False)

caixaTextoUF = QLineEdit(telacomplet)
caixaTextoUF.move(340, 230)
caixaTextoUF.setFixedWidth(40)
caixaTextoUF.setEnabled(False)

caixaTextoComplemento = QLineEdit(telacomplet)
caixaTextoComplemento.move(150, 270)
caixaTextoComplemento.setFixedWidth(200)

caixaTextoDataNasc = QLineEdit(telacomplet)
caixaTextoDataNasc.move(180, 310)
caixaTextoDataNasc.setFixedWidth(100)

caixaTextoRG = QLineEdit(telacomplet)
caixaTextoRG.move(150, 350)
caixaTextoRG.setFixedWidth(150)

caixaTextoNomeMae = QLineEdit(telacomplet)
caixaTextoNomeMae.move(150, 390)
caixaTextoNomeMae.setFixedWidth(300)

btnVerificarCampos = QPushButton('Ver campos necessários', telacomplet)
btnVerificarCampos.move(30, 430)     
btnVerificarCampos.clicked.connect(validarCampos)

botaoLimpar = QPushButton("Limpar", telacomplet)
botaoLimpar.move(200, 430) 
botaoLimpar.clicked.connect(LimparCampos)

btnCadastrar = QPushButton('Cadastrar', telacomplet)
btnCadastrar.move(320, 430)          
btnCadastrar.clicked.connect(Validarcad)

botaoBuscarCEP = QPushButton('Buscar CEP', telacomplet)
botaoBuscarCEP.move(390, 190)        
botaoBuscarCEP.clicked.connect(validaCampos)




telacomplet.show()
sys.exit(app.exec_())
