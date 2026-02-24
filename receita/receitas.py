import sys
import requests
from PyQt5 import uic, QtWidgets
from PyQt5.QtWidgets import QMessageBox


def traduzir(texto, destino="PT"):
    url = "https://api.mymemory.translated.net/get"
    params = {"q": texto, "langpair": f"EN|{destino}"}

    try:
        resposta = requests.get(url, params=params).json()
        return resposta["responseData"]["translatedText"]
    except:
        return texto  # Caso a API falhe, retorna o original


def buscar_receita(nome):
    url = f"https://www.themealdb.com/api/json/v1/1/search.php?s={nome}"
    response = requests.get(url)

    if response.status_code != 200:
        return f"Erro: {response.status_code}"

    dados = response.json()

    if not dados["meals"]:
        return "Nenhuma receita encontrada."

    receita = dados["meals"][0]

    nome_receita = traduzir(receita["strMeal"])
    instrucoes = traduzir(receita["strInstructions"])

    ingredientes = []
    for i in range(1, 21):
        ingrediente = receita[f"strIngredient{i}"]
        medida = receita[f"strMeasure{i}"]
        if ingrediente and ingrediente.strip():
            ingredientes.append(f"{ingrediente} - {medida}")

    return {
        "nome": nome_receita,
        "ingredientes": ingredientes,
        "instrucoes": instrucoes
    }


class Janela(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        uic.loadUi("main.ui", self)

        # Conectar botão
        self.pushButton.clicked.connect(self.buscar)

    def buscar(self):
        ingrediente = self.lineEdit.text().strip()

        if not ingrediente:
            QMessageBox.warning(self, "Erro", "Digite um ingrediente!")
            return

        resultado = buscar_receita(ingrediente)

        if isinstance(resultado, str):
            QMessageBox.information(self, "Resultado", resultado)
        else:
            texto = f"""
🍽 **Receita:** {resultado['nome']}

📝 **Ingredientes:**
"""
            for ing in resultado["ingredientes"]:
                texto += f" - {ing}\n"

            texto += f"""

📖 **Instruções:**
{resultado['instrucoes']}
"""

            QMessageBox.information(self, "Receita Encontrada", texto)


app = QtWidgets.QApplication(sys.argv)
janela = Janela()
janela.show()
app.exec_()
