# -*- coding:utf-8 -*-
import sys
from PyQt5.QtCore import QEvent, Qt, QUrl,QThread,pyqtSignal,QRect
from PyQt5.QtGui import QDesktopServices,QIcon
from PyQt5.QtWidgets import QApplication, QWidget,QFileDialog,QMessageBox
from qfluentwidgets import PrimaryPushButton,MessageBox,IndeterminateProgressRing,StrongBodyLabel
import logging,datetime

from SettingUI import Setting
from ReportUI import Reportwin
from mainFunc import *
from TrayIcon import TrayIcon
from basicFunc import ReadProcess,strToList
import gc
from Fileauth import changeEveryone

class ButtonView(QWidget):

    def __init__(self):
        super().__init__()
        # setTheme(Theme.DARK)
        self.setStyleSheet("ButtonView{background: rgb(255,255,255)}")

class MainWin(ButtonView):
    def __init__(self):
        super().__init__()
        # 开启日志
        self.tray_icon = TrayIcon(self)

        # 初始化
        InitAuto_Ai()
        self.setWindowTitle('导爷自动化工具V1.10')
        self.setWindowIcon(QIcon('./monkey.ico'))

        self.button_start = PrimaryPushButton('开始', self)
        self.button_start.setGeometry(QRect(50,50, 100, 40))

        self.button_help = PrimaryPushButton('帮助', self)
        self.button_help.setGeometry(QRect(190, 50, 100, 40))

        self.button_update = PrimaryPushButton('更新', self)
        self.button_update.setGeometry(QRect(330, 50, 100, 40))


        self.button_setting = PrimaryPushButton('设置', self)
        self.button_setting.setGeometry(QRect(50, 150, 100, 40))

        self.button_log= PrimaryPushButton('日志', self)
        self.button_log.setGeometry(QRect(190, 150, 100, 40))

        self.button_report = PrimaryPushButton('报告', self)
        self.button_report.setGeometry(QRect(330, 150, 100, 40))

        # use dark theme
        # setTheme(Theme.DARK)
        self.label_state = StrongBodyLabel(self)
        self.label_state.setGeometry(QRect(50, 260, 100, 40))

        self.progress_ring = IndeterminateProgressRing(self)
        self.progress_ring.setGeometry(QRect(190, 250, 100, 40))

        self.label_task = StrongBodyLabel(self)
        self.label_task.setGeometry(QRect(330,230,250,100))

        self.button_start.clicked.connect(self.Start)
        self.button_help.clicked.connect(self.Help)
        self.button_update.clicked.connect(self.Update)

        self.button_setting.clicked.connect(self.Setting)
        self.button_log.clicked.connect(self.Log)
        self.button_report.clicked.connect(self.Report)

        # 隐藏状态
        self.label_state.setVisible(False)
        self.progress_ring.setVisible(False)
        self.label_task.setVisible(False)

        self.setFixedSize(480, 360)
        # 实例化
        self.SetWin = Setting()
        self.RepWin = Reportwin()
        # 线程1
        self.mythread = MyThread()
        self.mythread.signal.connect(self.callback)
        # 进度条线程
        self.mythread1 = MyThreadBar()
        self.mythread1.signalbar.connect(self.callbackBar)

        self.setStyleSheet('Demo{background:white}')

    # 重写关闭事件，sys.exit(0)保证主窗口关闭后，子窗体一起关闭
    def closeEvent(self, event):
        reply = QMessageBox.question(self, '退出提示', "是否最小化至托盘？", QMessageBox.Yes | QMessageBox.No,QMessageBox.No)
        if reply == QMessageBox.Yes:
            event.ignore()
            self.hide()
            self.tray_icon.show()  # 显示最小化托盘图标
        else:
            event.accept()
            self.tray_icon.quit()  # 关闭并退出托盘对象

    def changeEvent(self, event):
        if event.type() == QEvent.WindowStateChange:
            if self.windowState() & Qt.WindowMinimized:
                event.ignore()
                self.hide()
                self.tray_icon.show()  # 显示最小化托盘图标

    def callbackBar(self,i):
        if i[3] != '完成':
            self.label_task.setText(f' {i[0]}\n{i[1]}\n正在{i[2]}')
            gc.collect()
        else:
            self.label_state.setVisible(False)
            self.progress_ring.setVisible(False)
            self.label_task.setVisible(False)

    def callback(self,i):
        if i == True:
            gc.collect()
            self.button_log.setEnabled(True)
            self.button_help.setEnabled(True)
            self.button_update.setEnabled(True)
            self.button_report.setEnabled(True)
            self.button_setting.setEnabled(True)
            self.button_start.setEnabled(True)
            self.label_state.setVisible(False)
            self.progress_ring.setVisible(False)
            self.label_task.setVisible(False)
            title = '消息'
            content = """导账已经完成，请查看【报告】！"""
            w = MessageBox(title, content, self)
            # w.setTitleBarVisible(False)
            if w.exec():
                print('Yes button is pressed')
                a = changeEveryone()
                del a
            else:
                print('Cancel button is pressed')
                a = changeEveryone()
                del a
        else:
            if i == True:
                gc.collect()
                self.button_log.setEnabled(True)
                self.button_help.setEnabled(True)
                self.button_update.setEnabled(True)
                self.button_report.setEnabled(True)
                self.button_setting.setEnabled(True)
                self.button_start.setEnabled(True)
                self.label_state.setVisible(False)
                self.progress_ring.setVisible(False)
                self.label_task.setVisible(False)
                title = '消息'
                content = """导账已经完成(出现了异常），请查看【报告】！"""
                w = MessageBox(title, content, self)
                # w.setTitleBarVisible(False)
                if w.exec():
                    print('Yes button is pressed')
                    a = changeEveryone()
                    del a
                else:
                    print('Cancel button is pressed')
                    a = changeEveryone()
                    del a
    def Start(self):
        logging.info('点击了开始按钮')
        gc.collect()
        self.button_log.setEnabled(False)
        self.button_help.setEnabled(False)
        self.button_update.setEnabled(False)
        self.button_report.setEnabled(False)
        self.button_setting.setEnabled(False)
        self.button_start.setEnabled(False)
        self.label_state.setVisible(True)
        self.progress_ring.setVisible(True)
        self.label_task.setVisible(True)
        self.label_state.setText('导账状态：')
        self.mythread.start()
        self.mythread1.start()
    def Help(self):
        logging.info('点击了帮助按钮')
        helpdir = os.getcwd() +'\\help\\help.doc'
        if not Existfiles(helpdir):
            title = '帮助'
            content = """帮助文档不存在！"""
            w = MessageBox(title, content, self)
            # w.setTitleBarVisible(False)
            if w.exec():
                print('Yes button is pressed')
            else:
                print('Cancel button is pressed')
        else:
            logcontent = QDesktopServices.openUrl(QUrl.fromLocalFile(helpdir))


    def Update(self):
        logging.info('点击了更新按钮')
        title = '软件更新'
        content = """该功能后续更新，敬请期待！"""
        w = MessageBox(title, content, self)
        # w.setTitleBarVisible(False)
        if w.exec():
            print('Yes button is pressed')
        else:
            print('Cancel button is pressed')
    def Setting(self):
        logging.info('点击了设置按钮')
        self.SetWin.show()
        self.SetWin.raise_()
    def Log(self):
        logging.info('点击了日志按钮')
        basefile = os.getcwd()
        logfile =basefile+'\\'+'logs'
        openlog = QFileDialog.getOpenFileName(self, '打开日志', logfile,"logs file(*.log)")
        try:
            logcontent = QDesktopServices.openUrl(QUrl.fromLocalFile(openlog[0]))
        except:
            pass
    def Report(self):
        logging.info('点击了报告按钮')
        self.RepWin.show()
        self.RepWin.raise_()
class MyThreadBar(QThread):
    signalbar = pyqtSignal(list)  # 设置触发信号传递的参数数据类型,这里是字符串
    def __init__(self):
        super(MyThreadBar, self).__init__()

    def run(self):  # 在启动线程后任务从这个函数里面开始执行
        while True:
            time.sleep(0.5)
            data = ReadProcess()
            if not data or data.strip() == '':
                continue
            parsed = strToList(data)
            if not parsed or not isinstance(parsed, list) or len(parsed) < 4:
                time.sleep(0.5)
                continue
            self.signalbar.emit(parsed)
            if parsed[3] == '完成':
                break


class MyThread(QThread):
    signal = pyqtSignal(bool)
    def __init__(self):
        super(MyThread,self).__init__()
    def run(self):
        # 开始导账
        try:
            logging.info('元神启动')
            start = MihayoStart()
            # print('start',start)
            self.signal.emit(start)
        except Exception as e:
            logging.info(f'异常：{e}')
            start = False
            self.signal.emit(start)

if __name__ == '__main__':
    # enable dpi scale
    # 开启日志
    logname = datetime.datetime.now().strftime('%Y-%m-%d')
    LOG_FORMAT = "%(asctime)s - %(levelname)s - %(message)s"
    DATE_FORMAT = "%m/%d/%Y %H:%M:%S %p"
    createfile = mkdir('.\logs')  # 生成日志
    logging.basicConfig(filename=f'.\logs\{logname}.log', level=logging.DEBUG, format=LOG_FORMAT, datefmt=DATE_FORMAT)
    logging.info('日志系统初始化结束！')
    # 初始化数据
    # 开启界面
    app = QApplication(sys.argv)
    QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps)
    app.setQuitOnLastWindowClosed(False)
    w = MainWin()
    w.show()
    sys.exit(app.exec_())

