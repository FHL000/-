import subprocess
import sys

import torch
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QHBoxLayout, QLineEdit, QTextEdit, QComboBox, QLabel,QStyleFactory
from PyQt5.QtCore import Qt
from subprocess import call
from torch_古诗生成_3_5 import Poetry_Model_lstm
import torch_古诗生成_3_5
import re

def remove_ansi_escape_sequences(text):
    ansi_escape_regex = re.compile(r'\x1B\[[0-?]*[ -/]*[@-~]')
    return ansi_escape_regex.sub('', text)
class PoemGenerator(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('古诗生成器')
        self.resize(500, 500)
        self.center()

        poem_length_label = QLabel('请选择生成五言诗还是七言诗:', self)
        self.poem_length_combobox = QComboBox(self)
        self.poem_length_combobox.addItems(['五', '七'])

        poem_type_label = QLabel('请选择随机生成还是藏头诗:', self)
        self.poem_type_combobox = QComboBox(self)
        self.poem_type_combobox.addItems(['随机生成', '藏头诗'])

        self.input_textbox = QLineEdit(self)
        self.input_textbox.setPlaceholderText('输入藏头诗的前四个字')

        self.output_textbox = QTextEdit(self)
        self.output_textbox.setFont(QFont("楷体", 40))
        
        generate_button = QPushButton('生成', self)
        generate_button.clicked.connect(self.generate_poem)

        hbox1 = QHBoxLayout()
        hbox1.addWidget(poem_length_label)
        hbox1.addWidget(self.poem_length_combobox)

        hbox2 = QHBoxLayout()
        hbox2.addWidget(poem_type_label)
        hbox2.addWidget(self.poem_type_combobox)

        vbox = QVBoxLayout()
        vbox.addLayout(hbox1)
        vbox.addLayout(hbox2)
        vbox.addWidget(self.input_textbox)
        vbox.addWidget(self.output_textbox)
        vbox.addWidget(generate_button)

        self.setLayout(vbox)

    def center(self):
        frameGm = self.frameGeometry()
        screen = QApplication.desktop().screenNumber(QApplication.desktop().cursor().pos())
        centerPoint = QApplication.desktop().screenGeometry(screen).center()
        frameGm.moveCenter(centerPoint)
        self.move(frameGm.topLeft())

    def generate_poem(self):
        poem_length = self.poem_length_combobox.currentText()
        poem_type = self.poem_type_combobox.currentText()
        if poem_length == '五' and poem_type == '随机生成':
            result = subprocess.run(['python', 'torch_古诗生成_3_5_s.py'], stdout=subprocess.PIPE)
            output = result.stdout.decode('utf-8')
            output = remove_ansi_escape_sequences(output)
            output = output.replace('，', '，\n')
            output = output.replace('。', '。\n')
            self.output_textbox.setPlainText(output)
        elif poem_length == '七' and poem_type == '随机生成':
            result = subprocess.run(['python', 'torch_古诗生成_3_7_s.py'], stdout=subprocess.PIPE)
            output = result.stdout.decode('utf-8')
            output = remove_ansi_escape_sequences(output)
            output = output.replace('，', '，\n')
            output = output.replace('。', '。\n')
            self.output_textbox.setPlainText(output)
        elif poem_length == '五' and poem_type == '藏头诗':
            result = subprocess.run(['python', 'torch_古诗生成_3_5.py'], stdout=subprocess.PIPE)
            output = result.stdout.decode('utf-8')
            output = remove_ansi_escape_sequences(output)
            output = output.replace('，', '，\n')
            output = output.replace('。', '。\n')
            self.output_textbox.setPlainText(output)
        elif poem_length == '七' and poem_type == '藏头诗':
            result = subprocess.run(['python', 'torch_古诗生成_3_7.py'], stdout=subprocess.PIPE)
            output = result.stdout.decode('utf-8')
            output = remove_ansi_escape_sequences(output)
            output = output.replace('，', '，\n')
            output = output.replace('。', '。\n')
            self.output_textbox.setPlainText(output)



if __name__ == '__main__':
    QApplication.setStyle(QStyleFactory.create('Fusion'))
    app = QApplication(sys.argv)
    ex = PoemGenerator()
    ex.show()
    sys.exit(app.exec_())
