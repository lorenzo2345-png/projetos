import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel

app = QApplication(sys.argv)

janela = QWidget()
janela.setWindowTitle("Teste PyQt5")
janela.resize(300, 200)

label = QLabel("PyQt5 está funcionando!", janela)
label.move(60, 80)

janela.show()
sys.exit(app.exec_())
