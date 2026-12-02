from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QWidget, QHBoxLayout, QVBoxLayout, QLabel, QPushButton, QRadioButton, QGroupBox, QButtonGroup)

from random import shuffle

# Clase para las preguntas
class Question():
    def __init__(self, question_name:str, correct:str, wrong_1:str, wrong_2:str, wrong_3:str):
        self.question_name = question_name
        self.correct = correct
        self.wrong_1 = wrong_1
        self.wrong_2 = wrong_2
        self.wrong_3 = wrong_3

question_list = list() # []
# Agregando preguntas a nuestra lista
question_list.append(Question('En que año salio el juego Super Mario 64?', '1996', '2000', '1998', '1991'))

question_list.append(Question('Cual es la consola mas vendida de todos los tiempos?', 'Playstation 2', 'Nintendo 64', 'Playstation 3', 'Nintendo Switch'))

question_list.append(Question('Cuantas zonas tiene el mapa de Hollow Knight?', '17', '12', '20', '16'))

print(question_list[1].correct) # VALIDANDO QUE LA CLASE ESTE CORRECTA

# APP
app = QApplication([])
screen = QWidget()
screen.setWindowTitle('Memory App')
screen.resize(400, 300)

# WIDGETS
texto_pregunta = QLabel('Texto de la pregunta')
boton = QPushButton('Responder')

botones_respuesta = QGroupBox('Opciones de Respuesta')
opcion_1 = QRadioButton('Opción 1')
opcion_2 = QRadioButton('Opción 2')
opcion_3 = QRadioButton('Opción 3')
opcion_4 = QRadioButton('Opción 4')

radio_group = QButtonGroup() # Agrupando los botones
radio_group.addButton(opcion_1)
radio_group.addButton(opcion_2)
radio_group.addButton(opcion_3)
radio_group.addButton(opcion_4)

# DISEÑO DE LA CAJA DE BOTONES DE RADIO
layout_respuesta = QHBoxLayout()
col_1 = QVBoxLayout() # Columna para botones 1 y 2
col_1.addWidget(opcion_1)
col_1.addWidget(opcion_2)
col_2 = QVBoxLayout() # Columna para botones 3 y 4
col_2.addWidget(opcion_3)
col_2.addWidget(opcion_4)
# Estableciendo el layout de respuestas
layout_respuesta.addLayout(col_1)
layout_respuesta.addLayout(col_2)
botones_respuesta.setLayout(layout_respuesta)

# DISEÑO PARA LA CAJA DE MUESTRA DE INFORMACION
info_respuesta = QGroupBox('Resultado:')
texto_info = QLabel('Respuesta correcta o incorrecta')
texto_correcta = QLabel('Mostrar la respuesta correcta')

layout_info = QVBoxLayout()
layout_info.addWidget(texto_info, alignment=Qt.AlignLeft)
layout_info.addWidget(texto_correcta, alignment=Qt.AlignCenter)
info_respuesta.setLayout(layout_info)

# DISEÑO
main_layout = QVBoxLayout()
row_1 = QHBoxLayout() # Texto para la pregunta
row_1.addWidget(texto_pregunta, alignment= Qt.AlignCenter)
row_2 = QHBoxLayout() # Opciones de respuesta
row_2.addWidget(botones_respuesta)
row_2.addWidget(info_respuesta)
row_3 = QHBoxLayout() # Boton para validar
row_3.addWidget(boton, alignment= Qt.AlignCenter)

main_layout.addLayout(row_1)
main_layout.addLayout(row_2)
main_layout.addLayout(row_3)

info_respuesta.hide()
screen.setLayout(main_layout)

# LOGICA DE LA APP
def show_results():
    botones_respuesta.hide() # Escondiendo los botones
    info_respuesta.show() # Mostrando el resultado
    boton.setText('Siguiente Pregunta')

def show_question():
    botones_respuesta.show()
    info_respuesta.hide()
    boton.setText('Responder')
    radio_group.setExclusive(False)
    opcion_1.setChecked(False)
    opcion_2.setChecked(False)
    opcion_3.setChecked(False)
    opcion_4.setChecked(False)
    radio_group.setExclusive(True) # Solo puede seleccionarse uno


################################################################
answers = [opcion_1, opcion_2, opcion_3, opcion_4] # Lista con mis opciones de respuesta

def ask_question(question:Question):
    shuffle(answers) # Cambiar aleatoriamente la posicion de los botones
    answers[0].setText(question.correct)
    answers[1].setText(question.wrong_1)
    answers[2].setText(question.wrong_2)
    answers[3].setText(question.wrong_3)
    texto_pregunta.setText(question.question_name)
    texto_correcta.setText(question.correct)
    show_question()

def show_correct(result:str):
    texto_info.setText(result)
    show_results()

def check_answer():
    if answers[0].isChecked():
        show_correct('Respuesta Correcta!')
    else:
        if answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
            show_correct('Respuesta Incorrecta!. La respuesta es:')

def next_question():
    ask_question(question_list[1])

def start_test():
    if boton.text() == 'Responder':
        check_answer()
    elif boton.text() == 'Siguiente Pregunta':
        next_question()

boton.clicked.connect(start_test)


ask_question(question_list[0])
screen.show()
app.exec_()
