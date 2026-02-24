import requests
import sys
from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QMessageBox
from urllib.parse import quote

VIACEP = "https://viacep.com.br/ws/{}/json/"

CLIMA_API = "https://api.hgbrasil.com/weather?format=json-cors&key=a3c2217c&city_name={}" 


def limpaCampos_dados_endereco(TelaClima):
    
    TelaClima.caixaTextoRua.clear()
    TelaClima.caixaTextoBairro.clear()
    TelaClima.caixaTextoCidade.clear()
    TelaClima.caixaTextoUF.clear()

def limpaCampos(TelaClima):
    
    TelaClima.caixaTextoCEP.clear()
    limpaCampos_dados_endereco(TelaClima)
    TelaClima.caixaTextoCEP.setFocus()
    TelaClima.botaoClima.setEnabled(False)

def tratarClima(TelaClima):
    
    
    cidade = TelaClima.caixaTextoCidade.text()
    estado = TelaClima.caixaTextoUF.text()
    
    if not cidade or not estado:
        QMessageBox.warning(TelaClima, "Atenção", "É necessário um endereço válido para consultar o clima.")
        return

    
    localizacao = quote(cidade) 
    url_clima = CLIMA_API.format(localizacao)

    try:
        response = requests.get(url_clima, timeout=7)
        response.raise_for_status()
        dados = response.json()

        if "results" in dados and "temp" in dados["results"]:
            clima = dados["results"].get("description", "N/A")
            temperatura = dados["results"].get("temp", "N/A")
            velocidade_vento = dados["results"].get("wind_speedy", "N/A")
            
            mensagem_clima = (
                f"Local: {cidade}/{estado}\n"
                f"Condição: {clima}\n"
                f"Temperatura: {temperatura}°C\n"
                f"Vento: {velocidade_vento}"
            )

            QMessageBox.information(TelaClima, "Clima Atual", mensagem_clima)
        else:
            QMessageBox.critical(TelaClima, "Erro", "Não foi possível obter os dados climáticos. Tente novamente ou verifique a cidade.")
    
    except requests.exceptions.RequestException:
        QMessageBox.critical(TelaClima, "Erro de Conexão", "Erro ao buscar clima. Verifique sua conexão.")
    except Exception as e:
        QMessageBox.critical(TelaClima, "Erro Inesperado", f"Ocorreu uma exceção: {str(e)}")


def tratarCEP(TelaClima, codigoCEP):
    """Busca o endereço na API ViaCEP e preenche os campos, acessando-os via TelaClima."""
    url = VIACEP.format(codigoCEP)
    TelaClima.botaoClima.setEnabled(False)
    limpaCampos_dados_endereco(TelaClima) 

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status() 
        
        dados = response.json()

        if dados.get("erro") == True:
            QMessageBox.critical(TelaClima, "Erro", "CEP não encontrado na base de dados do VIACEP.")
            TelaClima.caixaTextoCEP.setFocus()
        else:
       
            TelaClima.caixaTextoRua.setText(dados.get('logradouro', ''))
            TelaClima.caixaTextoBairro.setText(dados.get('bairro', ''))
            TelaClima.caixaTextoCidade.setText(dados.get('localidade', ''))
            TelaClima.caixaTextoUF.setText(dados.get('uf', ''))
            
            cidade = TelaClima.caixaTextoCidade.text()
            uf = TelaClima.caixaTextoUF.text()

            if cidade and uf:
                TelaClima.botaoClima.setEnabled(True)
                QMessageBox.information(TelaClima, "Consulta de CEP", "Endereço encontrado com sucesso.")
            else:
                QMessageBox.warning(TelaClima, "Atenção", "Endereço encontrado, mas sem informações de Cidade/UF completas. Clima indisponível.")
                TelaClima.botaoClima.setEnabled(False)

    
    except requests.exceptions.RequestException:
        QMessageBox.critical(TelaClima, "Erro de Conexão", 
                             "Ocorreu um erro de conexão ao buscar o CEP.")
        limpaCampos_dados_endereco(TelaClima)
    except Exception as e:
        QMessageBox.critical(TelaClima, "Erro Inesperado", f"Ocorreu uma exceção: {str(e)}")


def validaCampo(TelaClima):
    
    codigoCEP = TelaClima.caixaTextoCEP.text().replace("-", "").strip()

    if len(codigoCEP) != 8 or not codigoCEP.isdigit():
        QMessageBox.critical(TelaClima, "Atenção", "O **CEP** precisa ser informado corretamente (8 dígitos).")
        TelaClima.caixaTextoCEP.setFocus()
        return

    tratarCEP(TelaClima, codigoCEP)


def _setup_initial_state(TelaClima):
    

    TelaClima.caixaTextoCEP.setInputMask("00000-000")
    TelaClima.caixaTextoCEP.setPlaceholderText("Ex: 00000-000")
    TelaClima.botaoClima.setEnabled(False) 
    
    TelaClima.caixaTextoRua.setReadOnly(True)
    TelaClima.caixaTextoBairro.setReadOnly(True)
    TelaClima.caixaTextoCidade.setReadOnly(True)
    TelaClima.caixaTextoUF.setReadOnly(True)

    
    TelaClima.botaoBuscarCEP.clicked.connect(lambda: validaCampo(TelaClima))
    TelaClima.botaoLimpar.clicked.connect(lambda: limpaCampos(TelaClima))
    TelaClima.botaoClima.clicked.connect(lambda: tratarClima(TelaClima))



if __name__ == '__main__':
    app = QApplication(sys.argv)
    TelaClima = uic.loadUi('TelaClima.ui')
    _setup_initial_state(TelaClima)
    TelaClima.show()
    sys.exit(app.exec_())
