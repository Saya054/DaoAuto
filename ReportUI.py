# coding: utf-8
import sys,os

from PyQt5.QtCore import QModelIndex, Qt
from PyQt5.QtGui import QPalette,QIcon
from PyQt5.QtWidgets import QApplication, QStyleOptionViewItem,  QTableWidgetItem, QWidget,QGridLayout,QHeaderView

from qfluentwidgets import TableWidget, isDarkTheme,TableItemDelegate,ComboBox,SearchLineEdit,PrimaryPushButton
from ReportDbfunc import BaseDBfunc
from basicFunc import reportRebuild


class CustomTableItemDelegate(TableItemDelegate):
    """ Custom table item delegate """

    def initStyleOption(self, option: QStyleOptionViewItem, index: QModelIndex):
        super().initStyleOption(option, index)
        if index.column() != 1:
            return

        if isDarkTheme():
            option.palette.setColor(QPalette.Text, Qt.white)
            option.palette.setColor(QPalette.HighlightedText, Qt.white)
        else:
            option.palette.setColor(QPalette.Text, Qt.red)
            option.palette.setColor(QPalette.HighlightedText, Qt.red)


class Reportwin(QWidget):

    def __init__(self):
        super().__init__()
        # setTheme(Theme.DARK)
        self.setWindowTitle('报告')
        self.setWindowIcon(QIcon('./monkey.ico'))
        self.flag = 0
        self.initUI()
    def initUI(self):
        # 字段选框
        self.combo_key = ComboBox(self)
        items = ['任务ID','问题号','账套号','任务类型','最终状态','备注']
        self.combo_key.addItems(items)
        self.combo_key.setCurrentIndex(0)
        # 查询数值填写框
        self.lineEdit_Search = SearchLineEdit(self)
        self.button_Search = PrimaryPushButton('查询', self)



        # 结果显示
        self.tableView = TableWidget(self)

        # NOTE: use custom item delegate
        # self.tableView.setItemDelegate(CustomTableItemDelegate(self.tableView))

        # select row on right-click
        # self.tableView.setSelectRightClickedRow(True)

        self.tableView.setWordWrap(False)
        # self.tableView.setRowCount(10)
        self.tableView.setColumnCount(6)

        self.tableView.verticalHeader().hide()
        self.tableView.setHorizontalHeaderLabels(['任务开始时间', '问题号', '账套号', '任务类型','最终状态','备注'])
        self.tableView.resizeColumnsToContents()
        self.tableView.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        # self.tableView.setSortingEnabled(True)

        self.setStyleSheet("Demo{background: rgb(249, 249, 249)} ")

        self.gridLayout = QGridLayout(self)
        self.gridLayout.addWidget(self.combo_key, 0,0,1,1)
        self.gridLayout.addWidget(self.lineEdit_Search, 0,1,1,2)
        self.gridLayout.addWidget(self.button_Search, 0,3,1,1)
        self.gridLayout.addWidget(self.tableView, 1,0,1,4)
        self.resize(1000, 300)

        self.button_Search.clicked.connect(self.Query)
    def Query(self):
        # 构建报告插入
        this_dir = os.getcwd()
        report_dir = this_dir + r'\report.db'
        # 获取参数查询
        key = self.combo_key.text()
        data = self.lineEdit_Search.text()
        if key =='任务开始时间':
            keyword = 'taskid'
        elif key == '问题号':
            keyword = 'issueno'
        elif key == '账套号':
            keyword = 'account'
        elif key == '任务类型':
            keyword = 'tasktype'
        elif key == '最终状态':
            keyword = 'statetype'
        else:
            keyword = 'marktype'
        self.tableView.clearContents()
        reportinfos =  BaseDBfunc(report_dir).getReport(keyword,data)
        # songInfos = [
        #     ['かばん', 'aiko', 'かばん', '2004', '5:04'],
        # ]
        if reportinfos:
            reportinfos = reportRebuild(reportinfos)
            reportinfos += reportinfos
            self.tableView.setRowCount(len(reportinfos))
            for i, reportInfo in enumerate(reportinfos):
                for j in range(6):
                    print(reportInfo[j])
                    self.tableView.setItem(i, j, QTableWidgetItem(reportInfo[j]))
    def closeEvent(self,event):
        self.flag = 1
        # This bit that won't seem to work in any combination!
        # self.ui.tableWidget.clearContents()
        self.tableView.clearContents()
        # self.ui.tableWidget.setColumnCount(0)
        # self.ui.tableWidget.setRowCount(0)
        self.hide()


# if __name__ == "__main__":
#     # enable dpi scale
#     QApplication.setHighDpiScaleFactorRoundingPolicy(
#         Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
#     QApplication.setAttribute(Qt.AA_EnableHighDpiScaling)
#     QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps)
#
#     app = QApplication(sys.argv)
#     w = Reportwin()
#     w.show()
#     app.exec()
