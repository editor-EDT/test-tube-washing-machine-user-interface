from PyQt5.QtWidgets import QDialog,QApplication,QPushButton
from PyQt5 import Qt
import sys
'''
待完成：
1.唤出窗口的位置
2.完成输入
3.窗口最上层
'''
class Screen(QDialog):
    def __init__(self,x,y,mw):
        super().__init__()
        self.move(x,y)
        self.setup(mw)
    def setup(self,mw):
        self.setWindowFlags(Qt.Qt.CustomizeWindowHint)
        self.setFixedSize(150,200)
        self.buttons = []
        a = ['1','2','3','4','5','6','7','8','9','0','<-','×']
        for x in range(len(a)):
            bn = QPushButton(a[x],self)
            bn.setGeometry(x%3*50,x//3*50,50,50)
            bn.clicked.connect(self.pressed)
            bn.mw = mw
            self.buttons.append(bn)
        
    def pressed(self):
        text = self.sender().text()
        print(text)
        if text == '<-':
            self.sender.mw.setValue(int(str(self.sender().mw.Value())[:-1]))
        elif text == '×':
            self.close()
        else:
            self.sender.mw.setValue(int(str(self.sender().mw.text())+text))

def run(x,y,mw):
    print(x,y,mw)
    a = Screen(x,y,mw)
    a.show()
    a.exec_()
