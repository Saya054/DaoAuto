from FileFunctions import get_list_dir,Data_to_bak,Existfiles
from ReportDbfunc import BaseDBfunc
import os

class IssueFileModel(object):
    def __init__(self,mode,sourcepath,keydict,taskid):
        self._mode = mode
        self._basepath =sourcepath
        self._keylist = keydict
        self._taskid = taskid
    def CreateRestorelist(self):
        # 构建报告插入
        this_dir = os.getcwd()
        report_dir = this_dir + r'\report.db'
        # 正式函数
        backuplist = []
        firstdir = self._basepath
        seconddir = self._keylist[self._mode]["keypath"]
        path = firstdir + '\\' + seconddir
        if Existfiles(path):
            issueno_dirs = get_list_dir(path)
            print('issueno_dirs', issueno_dirs)
            for issuedir in issueno_dirs:
                try:
                    # step1:先把下面的ba_文件都改成zip后缀,并解压，获取所有解压的路径
                    issueno = issuedir.split('\\')[-1]
                    issue_bakdir_list = Data_to_bak(issuedir)
                    for bakdir in issue_bakdir_list:
                        print(bakdir.replace(issuedir,'').split('\\'))
                        if len(bakdir.replace(issuedir,'').split('\\'))>2:
                            account = bakdir.replace(issuedir,'').split('\\')[-2]
                        else:
                            account = bakdir.replace(issuedir,'').split('\\')[-1].split('.')[-2]
                        reporter1 = BaseDBfunc(report_dir).InsertIssue(self._taskid,issueno)
                        reporter2 = BaseDBfunc(report_dir).InsertAcct(self._taskid,issueno,account)
                        backuplist.append([bakdir,issueno,account])
                except Exception as e:
                    pass
        return backuplist

# if __name__ =='__main__':
#     mode = 'U8_T3'
#     keydict ={
#   "U8_V10":{
#     "keypath":"U8" ,
#     "pathlevel":"account",
#     "isAll":"False",
#   "datatype": ["BA_","BAK","ba_","mdf"]},
#    "U8_T3":{ "keypath":"用友" ,
#     "pathlevel":"issue",
#     "isAll":"True",
#     "datatype": ["BA_","BAK","ba_","mdf"]},
#    "Kis": {"keypath":"金蝶" ,
#     "pathlevel":"issue",
#     "isAll":"True",
#     "datatype": ["BA_","BAK","ba_","mdf"]},
#    "T+":{"keypath":"T+" ,
#     "pathlevel":"issue",
#     "isAll":"True",
#     "datatype": ["BA_","BAK","ba_","mdf"]}
# }
#     sourcepath = 'D:\自动化处理导账'
#     task_id = '123'
#     a = IssueFileModel(mode,sourcepath,keydict,task_id)
#     b = a. CreateRestorelist()
#     print(b)