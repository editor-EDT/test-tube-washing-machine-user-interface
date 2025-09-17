#!/usr/bin/python3
# -*- coding: utf-8 -*-
from PyQt5.QtWidgets import QWidget,QApplication,QPushButton,QLabel,QSpinBox,QMainWindow
from PyQt5 import QtGui,QtCore
from PyQt5.QtCore import QCoreApplication
import sys
import RPi.GPIO as GPIO
import time
import os
import keyboard
abs_path = sys.path[0] #'/home/pi/Desktop/Rpi_TubeWasher/'
background_img_path = os.path.normpath(abs_path+"/img/background.png")
valve_on_img_path = os.path.normpath(abs_path+"/img/valve_on.png")
valve_close_img_path = os.path.normpath(abs_path+"/img/valve_close.png")
channel_on_img_path = os.path.normpath(abs_path+"/img/channel_on.png")
channel_close_img_path = os.path.normpath(abs_path+"/img/channel_close.png")
#print(valve_on_img_path)

class PushButton(QPushButton):
    relay = [5,6,13,16,19,20,21,26]
    def mousePressEvent(self,event):
        print('run')
        if self.y() == 0:
            print(event.x(),event.y())
            GPIO.output(self.relay[6],GPIO.LOW)
            GPIO.output(self.relay[7],GPIO.HIGH)
        else:
            print(event.x(),event.y())
            GPIO.output(self.relay[6],GPIO.HIGH)
            GPIO.output(self.relay[7],GPIO.LOW)
    def mouseReleaseEvent(self,event):
            GPIO.output(self.relay[6],GPIO.HIGH)
            GPIO.output(self.relay[7],GPIO.HIGH)
class SpinBox(QSpinBox):
    def mousePressEvent(self,event):
        keyboard.run(self.x()-150,self.y(),self)
class Screen(QMainWindow):
    def setup(self):
        self.relay = [5,6,13,16,19,20,21,26]
        GPIO.setmode(GPIO.BCM)
        GPIO.setwarnings(False)
        for x in range(8):
            GPIO.setup(self.relay[x], GPIO.OUT)
            GPIO.output(self.relay[x], GPIO.HIGH)
        self.setWindowTitle('TubeWasher_ver1.1')
        self.width = QApplication.desktop().width()
        self.height = QApplication.desktop().height()
        self.background = QLabel(self)
        self.background.setGeometry(0,0,self.width,self.height)
        self.background.setStyleSheet('QLabel{border-image: url(%s)}'%background_img_path)

        self.font1 = QtGui.QFont()
        self.font1.setPixelSize (40)
        self.font2 = QtGui.QFont()
        self.font2.setPixelSize (22)
        self.font2.setBold(True)

        self.start = QPushButton('start',self)
        self.start.setGeometry(self.width//2-155, 0, 150, 75)
        self.start.setFont(self.font1)
        self.start.clicked.connect(self.start_)
        
        self.stop = QPushButton('stop',self)
        self.stop.setGeometry(self.width//2+5, 0, 150, 75)
        self.stop.setFont(self.font1)
        self.stop.setEnabled(False)
        self.stop.clicked.connect(self.stop_)

        self.valve_li =[]
        setcorrect = [27,10,-14]
        f = open(abs_path+'/last.txt','r')
        setercorrect = [[0,0,0],[int(f.readline()[:-1]),int(f.readline()[:-1]),0]]
        f.close()
        for i in range(2):
            for j in range(3):
                self.valve = QLabel(self)
                self.valve.setStyleSheet('QLabel{border-image: url(%s)}'%valve_on_img_path)
                self.valve.setGeometry(self.width//4*(2*i+1), self.height//4*(j+1)-50+setcorrect[j], 50, 50)
                if setercorrect[i][j]:
                    self.timer_seter = SpinBox(self)
                    self.timer_seter.setGeometry(self.width//4*(2*i+1)+65, self.height//4*(j+1)-100+setcorrect[j], 100, 60)
                    self.timer_seter.setFont (self.font1)
                    self.timer_seter.setMaximum(600)
                    self.timer_seter.setValue(setercorrect[i][j])
                    self.a = QLabel('s',self)
                    self.a.setGeometry(self.width//4*(2*i+1)+170, self.height//4*(j+1)-60+setcorrect[j], 50, 20)
                    self.valve_li.append([self.valve,self.timer_seter])
                else:
                    self.valve_li.append([self.valve,None])

        self.channels = []
        setcorrect_channels = [25,8,-16]
        for i in range(3):
            self.channels.append([QPushButton(self),False])
            self.channels[i][0].index = i
            self.channels[i][0].setStyleSheet('QPushButton{border-image: url(%s)}'%channel_close_img_path)
            self.channels[i][0].setGeometry(self.width//16-5, self.height//4*(i+1)-72+setcorrect_channels[i], 100, 100)
            self.channels[i][0].clicked.connect(lambda:self.channel_click())
        #print(self.channels)   

        self.shutdown = QPushButton('shutdown',self)
        self.shutdown.setGeometry(self.width-150,self.height-150,100,50)
        self.shutdown.clicked.connect(self.shutdown_)

        self.pushrod_up = PushButton('rod up',self)
        self.pushrod_up.setGeometry(155,0,100,40)
        self.pushrod_down = PushButton('rod down',self)
        self.pushrod_down.setGeometry(155,45,100,40)

        self.countdown1 = QLabel(self)
        self.countdown1.setGeometry(self.width//4*3+15, self.height//4-73, 50, 22)
        self.countdown1.setFont(self.font2)
        self.countdown1.setStyleSheet('QLabel{color: red}')
        self.countdown1.setVisible(False)
        self.countdown2 = QLabel(self)
        self.countdown2.setGeometry(self.width//4*3+15, self.height//4*2-90, 50, 22)
        self.countdown2.setFont(self.font2)
        self.countdown2.setStyleSheet('QLabel{color: red}')
        self.countdown2.setVisible(False)
    def shutdown_(self):
        os.system('shutdown -h now')
    def channel_click(self):
        #print(self.sender())

        if self.channels[self.sender().index][1]:
            #print('t')
            self.channels[self.sender().index][0].setStyleSheet('QPushButton{border-image: url(%s)}'%channel_close_img_path)
            self.channels[self.sender().index][1] = False
        else:
            #print('f')
            self.channels[self.sender().index][0].setStyleSheet('QPushButton{border-image: url(%s)}'%channel_on_img_path)
            self.channels[self.sender().index][1] = True
        #QApplication.processEvents()

    def start_(self):
        self.run = True
        self.start.setEnabled(False)
        self.stop.setEnabled(True)#这里设置，要函数最后执行（待解决）

        f = open(abs_path+'/last.txt','w')
        f.write(str(self.valve_li[3][1].value())+'\n')
        f.write(str(self.valve_li[4][1].value())+'\n')
        f.close()

        if self.run:
            for x in self.channels:
                x[0].setEnabled(False)

            GPIO.output(self.relay[1],GPIO.LOW)
            self.valve_li[4][0].setStyleSheet('QLabel{border-image: url(%s)}'%valve_close_img_path)
            self.time = 0
            for x in range(len(self.channels)):
                if self.channels[x][1]:
                    self.valve_li[x][0].setStyleSheet('QLabel{border-image: url(%s)}'%valve_close_img_path)
                    GPIO.output(self.relay[x+2],GPIO.LOW)
                else:
                    GPIO.output(self.relay[x+2],GPIO.HIGH)
            if self.channels[0][1]:
                GPIO.output(self.relay[6],GPIO.LOW)
                GPIO.output(self.relay[7],GPIO.HIGH)

                GPIO.output(self.relay[5],GPIO.LOW)
            
            self.countdown2.setVisible(True)
        start_time = time.time()
        while self.run:
            if self.time >= self.valve_li[4][1].value():
                self.valve_li[4][0].setStyleSheet('QLabel{border-image: url(%s)}'%valve_on_img_path)
                GPIO.output(self.relay[1],GPIO.HIGH)
                break
            self.countdown2.setText(str(self.valve_li[4][1].value()-self.time))
            QApplication.processEvents()
            self.time = int(time.time()-start_time)
            if self.channels[0][1]:
                if self.time%14 == 0:
                    if self.time//14%2 == 1:
                        GPIO.output(self.relay[6],GPIO.HIGH)
                        GPIO.output(self.relay[7],GPIO.LOW)
                    else:
                        GPIO.output(self.relay[6],GPIO.LOW)
                        GPIO.output(self.relay[7],GPIO.HIGH)
            #print(self.time)
        if self.run:
            self.countdown2.setVisible(False)
            QApplication.processEvents()

        print(self.channels,self.run)
        start_time = time.time()
        self.time = 0
        if self.channels[0][1]:

            GPIO.output(self.relay[5],GPIO.HIGH)
            print('TT')
            GPIO.output(self.relay[6],GPIO.HIGH)
            GPIO.output(self.relay[7],GPIO.HIGH)
            time.sleep(0.5)
            while self.time<8 and self.run:
                #print('HL')
                GPIO.output(self.relay[6],GPIO.HIGH)
                GPIO.output(self.relay[7],GPIO.LOW)
                self.time = time.time()-start_time

            GPIO.output(self.relay[6],GPIO.HIGH)
            GPIO.output(self.relay[7],GPIO.HIGH)

        if self.run:
            GPIO.output(self.relay[0],GPIO.LOW)
            self.valve_li[3][0].setStyleSheet('QLabel{border-image: url(%s)}'%valve_close_img_path)
            self.time = 0

            self.countdown1.setVisible(True)
        start_time = time.time()
        while self.run:
            if self.time >= self.valve_li[3][1].value():
                self.valve_li[3][0].setStyleSheet('QLabel{border-image: url(%s)}'%valve_on_img_path)
                GPIO.output(self.relay[0],GPIO.HIGH)
                break
            self.countdown1.setText(str(self.valve_li[3][1].value()-self.time))
            QApplication.processEvents()
            self.time = int(time.time()-start_time)
            #print(self.time)
        if self.run:
            self.countdown1.setVisible(False)
            self.start.setEnabled(True)
            self.stop.setEnabled(False)
            for x in self.channels:
                x[0].setEnabled(True)
            timer = 0
            for x in range(len(self.channels)):
                self.valve_li[x][0].setStyleSheet('QLabel{border-image: url(%s)}'%valve_on_img_path)
                GPIO.output(self.relay[x+2],GPIO.HIGH)
        self.run = False
    def stop_(self):
        self.run = False
        self.start.setEnabled(True)
        self.stop.setEnabled(False)
        self.countdown1.setVisible(False)
        self.countdown2.setVisible(False)
        for x in range(len(self.valve_li)):
            self.valve_li[x][0].setStyleSheet('QLabel{border-image: url(%s)}'%valve_on_img_path)
        for x in range(len(self.relay)):
            GPIO.output(self.relay[x],GPIO.HIGH)
        for x in range(len(self.channels)):
            self.channels[x][0].setEnabled(True)
        
        


if __name__ == '__main__':
    QCoreApplication.setAttribute(QtCore.Qt.AA_EnableHighDpiScaling)#屏幕分辨率自适应
    app = QApplication(sys.argv)
    a = Screen()
    a.setup()
    a.showMaximized()
    sys.exit(app.exec_())