from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit
from random import randint

app = QApplication([])
main_win = QWidget()
text = QLabel("Kliknutím zjistíte vítěze")
vitez = QLabel("?")
button = QPushButton("Generovat")
def nahodne_cislo():
    cislo = randint(1, 100)
    vitez.setText(f"Vítěz: {cislo}")

button.clicked.connect(nahodne_cislo)

line = QVBoxLayout()
line.addWidget(text, alignment=Qt.AlignCenter)
line.addWidget(vitez, alignment=Qt.AlignCenter)
line.addWidget(button, alignment=Qt.AlignCenter)
main_win.setLayout(line)

main_win.show()
app.exec_()