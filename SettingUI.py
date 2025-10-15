import os
import sys
from Configagent import mainConfig
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QApplication, QWidget,QGridLayout,QLineEdit
from qfluentwidgets import ( StrongBodyLabel,MessageBox, TitleLabel,PrimaryPushButton)


class Setting(QWidget):
    def __init__(self):
        super().__init__()
        # flag 用来刷新界面
        self.initUI()
    def initUI(self):
        self.flag = 0
        self.setWindowTitle('设置')
        self.setWindowIcon(QIcon('./monkey.ico'))
        basepath = os.getcwd()
        configpath = basepath +'\\' +'config.ini'
        configinfo = mainConfig(configpath)
        # 读取数据库配置
        driver, host, user, pwd = configinfo.Getconfig('DBConfig', 'driver'), configinfo.Getconfig('DBConfig',
                                                                                                   'host'), configinfo.Getconfig(
            'DBConfig', 'user'), configinfo.Getconfig('DBConfig', 'password')
        # 读取倒爷登录信息
        duser, dpwd = configinfo.Getconfig('DaoYeConfig', 'loginuser'), configinfo.Getconfig('DaoYeConfig', 'loginpwd')
        # 读取模式信息
        modelist = configinfo.GetValuelist('ModeConfig')
        # 读取json文件位置
        modejson, imgjson = configinfo.Getconfig('JsonConfig', 'modekeypath'), configinfo.Getconfig('JsonConfig',
                                                                                                    'imgpath')
        # 文件读写路径
        outputpath, datapath, temppath, changepath, outbakpath = configinfo.Getconfig('FileConfig',
                                                                                      'outputpath'), configinfo.Getconfig(
            'FileConfig', 'datapath'), configinfo.Getconfig('FileConfig', 'temppath'), configinfo.Getconfig(
            'FileConfig', 'changepath'), configinfo.Getconfig('FileConfig', 'outbakpath')
        daoconfigpath = configinfo.Getconfig('FileConfig', 'daooutpath')
        daooutputfile = ''
        if os.path.isfile(daoconfigpath):
            try:
                daooutputfile = mainConfig(daoconfigpath).Getconfig('ver', 'path', '')
            except KeyError:
                daooutputfile = ''

        # 数据库配置：
        self.Label_DBsetting =  TitleLabel('数据库配置')
        self.Label_driver = StrongBodyLabel('数据库驱动:')
        self.Line_driver = QLineEdit(self)
        self.Line_driver.setText(driver)

        self.Label_host = StrongBodyLabel('服务器地址:')
        self.Line_host = QLineEdit(self)
        self.Line_host.setText(host)

        self.Label_user = StrongBodyLabel('用户名:')
        self.Line_user = QLineEdit(self)
        self.Line_user.setText(user)

        self.Label_password = StrongBodyLabel('密码:')
        self.Line_password = QLineEdit(self)
        self.Line_password.setText(pwd)

        #倒爷配置：
        self.Label_DAOsetting = TitleLabel('导爷配置')
        self.Label_duser = StrongBodyLabel('导爷登录用户:')
        self.Line_duser = QLineEdit(self)
        self.Line_duser.setText(duser)

        self.Label_dpwd = StrongBodyLabel('导爷登录密码:')
        self.Line_dpwd = QLineEdit(self)
        self.Line_dpwd.setText(dpwd)

        # JSON参数配置：
        self.Label_JSONsetting = TitleLabel('JSON配置')
        self.Label_modeJson = StrongBodyLabel('模式JSON地址:')
        self.Line_modeJson = QLineEdit(self)
        self.Line_modeJson.setText(modejson)

        self.Label_imgJson = StrongBodyLabel('图片JSON地址:')
        self.Line_imgJson = QLineEdit(self)
        self.Line_imgJson.setText(imgjson)

        # 路径配置
        self.Label_Filesetting = TitleLabel('路径配置')
        self.Label_outputpath = StrongBodyLabel('Aud输出路径:')
        self.Line_outputpath  = QLineEdit(self)
        self.Line_outputpath .setText(outputpath)

        self.Label_datapath = StrongBodyLabel('采集数据源:')
        self.Line_datapath = QLineEdit(self)
        self.Line_datapath.setText(datapath)

        self.Label_temppath = StrongBodyLabel('临时数据路径:')
        self.Line_temppath = QLineEdit(self)
        self.Line_temppath.setText(temppath)

        self.Label_daooutpath  = StrongBodyLabel('导爷转换配置路径:')
        self.Line_daooutpath  = QLineEdit(self)
        self.Line_daooutpath .setText(daoconfigpath)

        self.Label_changepath = StrongBodyLabel('转换文件存储路径:')
        self.Line_changepath = QLineEdit(self)
        self.Line_changepath.setText(changepath)

        self.Label_audbakpath = StrongBodyLabel('AUD备份路径:')
        self.Line_audbakpath = QLineEdit(self)
        self.Line_audbakpath.setText(outbakpath)

        self.button_save = PrimaryPushButton('保存',self)
        self.button_save.setMinimumSize(100,30)
        self.button_cancle =PrimaryPushButton('退出',self)
        self.button_cancle.setMinimumSize(100, 30)


        self.button_save.clicked.connect(self.Save)
        self.button_cancle.clicked.connect(self.Cancle)

        self.gridLayout = QGridLayout(self)
        self.gridLayout.addWidget(self.Label_DBsetting,  0,0,1,1)
        self.gridLayout.addWidget(self.Label_driver, 1,0,1,1)
        self.gridLayout.addWidget(self.Line_driver, 1, 1,1,2)
        self.gridLayout.addWidget(self.Label_host, 2,0,1,1)
        self.gridLayout.addWidget(self.Line_host, 2,1,1,2)
        self.gridLayout.addWidget(self.Label_user, 3,0,1,1)
        self.gridLayout.addWidget(self.Line_user, 3, 1,1,2)
        self.gridLayout.addWidget(self.Label_password, 4,0,1,1)
        self.gridLayout.addWidget(self.Line_password, 4, 1,1,2)
        self.gridLayout.addWidget(self.Label_DAOsetting, 5, 0,1,1)
        self.gridLayout.addWidget(self.Label_duser, 6, 0,1,1)
        self.gridLayout.addWidget(self.Line_duser, 6, 1,1,2)
        self.gridLayout.addWidget(self.Label_dpwd, 7, 0,1,1)
        self.gridLayout.addWidget(self.Line_dpwd, 7, 1,1,2)
        self.gridLayout.addWidget(self.Label_JSONsetting, 8, 0,1,1)
        self.gridLayout.addWidget(self.Label_modeJson, 9, 0,1,1)
        self.gridLayout.addWidget(self.Line_modeJson, 9, 1,1,2)
        self.gridLayout.addWidget(self.Label_imgJson, 10, 0,1,1)
        self.gridLayout.addWidget(self.Line_imgJson, 10, 1,1,2)
        self.gridLayout.addWidget(self.Label_Filesetting, 11, 0,1,1)
        self.gridLayout.addWidget(self.Label_outputpath, 12, 0,1,1)
        self.gridLayout.addWidget(self.Line_outputpath, 12, 1,1,2)
        self.gridLayout.addWidget(self.Label_datapath, 13, 0,1,1)
        self.gridLayout.addWidget(self.Line_datapath, 13, 1,1,2)
        self.gridLayout.addWidget(self.Label_temppath, 14, 0,1,1)
        self.gridLayout.addWidget(self.Line_temppath, 14, 1,1,2)
        self.gridLayout.addWidget(self.Label_daooutpath, 15, 0,1,1)
        self.gridLayout.addWidget(self.Line_daooutpath, 15, 1,1,2)
        self.gridLayout.addWidget(self.Label_changepath, 16, 0,1,1)
        self.gridLayout.addWidget(self.Line_changepath, 16, 1,1,2)
        self.gridLayout.addWidget(self.Label_audbakpath, 17, 0,1,1)
        self.gridLayout.addWidget(self.Line_audbakpath, 17, 1,1,2)
        self.gridLayout.addWidget(self.button_save, 18, 0,1,1)
        self.gridLayout.addWidget(self.button_cancle, 18, 2,1,1)
        self.gridlayoutset(self.gridLayout)


        self.setFixedSize(480, 680)
    def gridlayoutset(self,layout):
        rowsize = 30
        columnsize = 160
        for row in range(layout.rowCount()):
            layout.setRowStretch(row, 1)
            layout.setRowMinimumHeight(row, rowsize)
        for col in range(layout.columnCount()):
            layout.setColumnStretch(col, 1)
            layout.setColumnMinimumWidth(col, columnsize)
    def Save(self):
        basepath = os.getcwd()
        configpath = basepath + '\\' + 'config.ini'
        configinfo = mainConfig(configpath)
        host = self.Line_host.text()
        suser = self.Line_user.text()
        spwd = self.Line_password.text()
        driver = self.Line_driver.text()
        duser = self.Line_duser.text()
        dpwd = self.Line_dpwd.text()
        modejson = self.Line_modeJson.text()
        imgjson = self.Line_imgJson.text()
        outputpath = self.Line_outputpath.text()
        datapath = self.Line_datapath.text()
        temppath = self.Line_temppath.text()
        daooutpath = self.Line_daooutpath.text()
        changepath = self.Line_changepath.text()
        augbakpath = self.Line_audbakpath.text()
        try:
            savehost = configinfo.Updateconfig('DBConfig','host',host)
            savesuser = configinfo.Updateconfig('DBConfig', 'user', suser)
            savespwd = configinfo.Updateconfig('DBConfig', 'password', spwd)
            savedriver = configinfo.Updateconfig('DBConfig', 'driver', driver)
            saveduser = configinfo.Updateconfig('DaoYeConfig', 'loginuser', duser)
            savedpwd = configinfo.Updateconfig('DaoYeConfig', 'loginpwd', dpwd)
            savemodejson = configinfo.Updateconfig('JsonConfig', 'modekeypath', modejson)
            saveimgjson = configinfo.Updateconfig('JsonConfig', 'imgpath', imgjson)
            saveoutputpath = configinfo.Updateconfig('FileConfig', 'outputpath', outputpath)
            savedatapath = configinfo.Updateconfig('FileConfig', 'datapath', datapath)
            savetemppath = configinfo.Updateconfig('FileConfig', 'temppath', temppath)
            savedaooutpath = configinfo.Updateconfig('FileConfig', 'daooutpath', daooutpath)
            savechangepath = configinfo.Updateconfig('FileConfig', 'changepath', changepath)
            saveaugbakpath = configinfo.Updateconfig('FileConfig', 'outbakpath', augbakpath)
            title = '消息'
            content = """配置保存成功！"""
            # w = MessageDialog(title, content, self)   # Win10 style message box
            w = MessageBox(title, content, self)
            w.show()
            print(1)
        except Exception as e:
            title = '警告'
            content = """配置保存失败！"""
            w = MessageBox(title, content, self)
            w.show()
            print(2)
    def Cancle(self):
        self.hide()
        # customize text color
        # self.vBoxLayout.itemAt(1).widget().setTextColor('#009faa', '#009faa')

        # setTheme(Theme.DARK)
        # self.setStyleSheet("QWidget{background: rgb(32, 32, 32)}")
    def closeEvent(self, event):
        self.flag =1
        self.hide()

# if __name__ == '__main__':
#     # enable dpi scale
#     QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
#     QApplication.setAttribute(Qt.AA_EnableHighDpiScaling)
#     QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps)
#
#     app = QApplication(sys.argv)
#     w = Setting()
#     w.show()
#     app.exec_()
