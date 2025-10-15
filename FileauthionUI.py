# coding:utf-8
import sys

from PyQt5.QtCore import Qt,QRect
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QApplication, QWidget
from qfluentwidgets import  PrimaryPushButton

from qfluentwidgets import MessageBox
from Fileauth import changeEveryone,initeveryone


class ButtonView(QWidget):

    def __init__(self):
        super().__init__()
        # setTheme(Theme.DARK)
        self.setStyleSheet("ButtonView{background: rgb(255,255,255)}")

class PushButtonDemo(ButtonView):

    def __init__(self):
        super().__init__()
        self.setWindowTitle('批量该权限工具')
        self.setWindowIcon(QIcon('./monkey.ico'))
        # primary color push button
        self.primaryButton1 = PrimaryPushButton('设置Everyone权限', self)
        self.primaryButton1.setGeometry(QRect(120, 60, 160, 60))
        self.resize(400, 240)

        self.primaryButton1.clicked.connect(self.Everyone)

    def Everyone(self):
        try:
            changeres = changeEveryone()
            print(changeres)
            if changeres[0] ==False and changeres[1]=='Allfailed':
                title = '消息'
                content = """修改Everyone权限，全部失败！"""
                w = MessageBox(title, content, self)
                if w.exec():
                    print('Yes button is pressed')
                else:
                    print('Cancel button is pressed')
            elif changeres[0] ==True:
                title = '消息'
                content = """修改Everyone权限全部成功！"""
                w = MessageBox(title, content, self)
                if w.exec():
                    print('Yes button is pressed')
                else:
                    print('Cancel button is pressed')
            else:
                title = '消息'
                content = f"""修改Everyone权限部分成功,失败的路径如下：{changeres[1]}！"""
                w = MessageBox(title, content, self)
                if w.exec():
                    print('Yes button is pressed')
                else:
                    print('Cancel button is pressed')
        except Exception as e:
            print(e)
            title = '消息'
            content = f"""修改Everyone权限失败,异常错误{e}"""
            w = MessageBox(title, content, self)
            if w.exec():
                print('Yes button is pressed')
            else:
                print('Cancel button is pressed')

if __name__ == '__main__':
    # enable dpi scale
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps)

    initeveryone()
    app = QApplication(sys.argv)
    w1 = PushButtonDemo()
    w1.show()
    # w2 = PushButtonDemo()
    # w2.show()
    app.exec_()