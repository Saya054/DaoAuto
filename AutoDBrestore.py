from basicFunc import *
from TsDBdriver import TsDBdriver
from ReportDbfunc import BaseDBfunc
import gc
import logging
class DBRestorer(object):
    def __init__(self,mode,driver,host,user,pwd,sourcepathinfolist,restorepath,keydict,taskid):
        self._mode = mode
        self._driver = driver
        self._host = host
        self._user = user
        self._pwd = pwd
        self._spathlist = sourcepathinfolist
        self._rspath = restorepath
        self._keylist = keydict
        self._taskid = taskid
    def SQL_Connect(self):
        logging.info('测试数据库连接')
        con = TsDBdriver(driver=self._driver,host= self._host,uname = self._user,upwd=self._pwd,basedb='master')
        if con.SQLcon():
            logging.info('测试数据库连接成功')
            return True
        else:
            logging.warning('测试数据库失败')
            return False
    def Mode_Chose(self):
        if self._mode=='U8_T3':
            t3mode = self.U8_T3_SQL_Mode()
            return t3mode
        elif self._mode =='U8_V10':
            v10mode = self.U8_V10_SQL_Mode()
            return v10mode
        elif self._mode =='T+':
            tplusmode = self.Tplus_SQL_Mode()
            return tplusmode
        elif self._mode =='Kis':
            kismode = self.Kis_SQL_Mode()
            return kismode
        else:
            pass
    def U8_T3_SQL_Mode(self):
        logging.info('T3模式恢复')
        # 构建报告插入
        this_dir = os.getcwd()
        report_dir = this_dir + r'\report.db'
        if self.SQL_Connect():
        #step1:获取需要的信息
            bak_dir = self._spathlist[0]
            issueno = self._spathlist[1]
            account = self._spathlist[2]
            #step2:
            # 获取还原用的sql
            restore_sqls = []
            con =  TsDBdriver(driver=self._driver,host= self._host,uname = self._user,upwd=self._pwd,basedb='master')
            try:
                restore_list = con.Get_bak_dblist(bak_dir)
                for dbinfo in restore_list:
                    gc.collect()
                    # 如果数据库重名就改掉名字
                    dblist = con.DBlist('master')
                    if dbinfo[1]+'_'+f'{issueno}' in dblist:
                        dbinfo[1] = dbinfo[1] + '副本'
                    else:
                        dbinfo[1] = dbinfo[1]
                        # 先要生成下文件夹，这样才不会导致恢复的时候找不到文件夹
                    if account=='':
                        tempdir_restore = mkdir(f'{self._rspath}\{issueno}\{dbinfo[1]}')
                        # 恢复数据
                        restore_sql = fr'''RESTORE DATABASE [{dbinfo[1]}_{issueno}] FROM  DISK = N'{bak_dir}' WITH  FILE = {dbinfo[0]},NOUNLOAD ,STATS = 10,RECOVERY,REPLACE 
            ,MOVE 'Ufmodel' TO '{self._rspath}\{issueno}\{dbinfo[1]}\ufdata.mdf'
            ,MOVE 'Ufmodel_LOG' TO '{self._rspath}\{issueno}\{dbinfo[1]}\ufdata.ldf'
            '''
                    else:
                        tempdir_restore = mkdir(f'{self._rspath}\{issueno}\{account}\{dbinfo[1]}')
                        # 恢复数据
                        restore_sql = fr'''RESTORE DATABASE [{dbinfo[1]}_{issueno}] FROM  DISK = N'{bak_dir}' WITH  FILE = {dbinfo[0]},NOUNLOAD ,STATS = 10,RECOVERY,REPLACE 
                                        ,MOVE 'Ufmodel' TO '{self._rspath}\{issueno}\{account}\{dbinfo[1]}\ufdata.mdf'
                                        ,MOVE 'Ufmodel_LOG' TO '{self._rspath}\{issueno}\{account}\{dbinfo[1]}\ufdata.ldf'
                                        '''
                    restore_sqls.append(restore_sql)
            except Exception as e:
                print('恢复失败')
                logging.warning('恢复失败，bak文件无法读取信息')
                reporter0 = BaseDBfunc(report_dir).InsertResult(self._taskid,issueno,account,tasknum='01',state=0,mark='Error10')
                return False
            print('restore_sqls',restore_sqls)
            #恢复数据
            for sql in restore_sqls:
                gc.collect()
                try:
                    # con = TsDBdriver(driver=self._driver, host=self._host, uname=self._user, upwd=self._pwd,basedb='master')
                    restore_t3_bak = con.Restore_DAO_DB(sql)
                    reporter0 = BaseDBfunc(report_dir).InsertResult(self._taskid, issueno, account, tasknum='01',state=1, mark='OK')
                    logging.info(f'恢复成功，{sql}')
                except Exception as e:
                    reporter0 = BaseDBfunc(report_dir).InsertResult(self._taskid, issueno, account, tasknum='01',state=0, mark='Error10')
                    logging.warning(f'恢复失败,{sql}')
                    pass
        else:
            issueno = self._spathlist[1]
            account = self._spathlist[2]
            reporter0 = BaseDBfunc(report_dir).InsertResult(self._taskid, issueno, account, tasknum='01', state=0, mark='Error10')
            logging.warning(f'恢复失败,{issueno}|{account}，连接失败')
            return False
    # u8模式走不一样的（需要一个个问题号下的账套一个个处理）
    def U8_V10_SQL_Mode(self):
        logging.info('U8模式恢复')
        # 构建报告插入
        this_dir = os.getcwd()
        report_dir = this_dir + r'\report.db'
        if self.SQL_Connect():
            print(1)
            # step1:获取需要的信息
            bak_dir = self._spathlist[0]
            issueno = self._spathlist[1]
            account = self._spathlist[2]
            print('bak_dir',bak_dir)
            # step2:
            # 获取还原用的sql
            restore_sqls = []
            con = TsDBdriver(driver=self._driver, host=self._host, uname=self._user, upwd=self._pwd,basedb='master')
            try:
                gc.collect()
                restore_list = con.Get_bak_dblist(bak_dir)
                for dbinfo in restore_list:
                # 如果数据库重名就改掉名字
                    if'UFMeta_'  in dbinfo[1]:
                        continue
                    else:
                        dblist = con.DBlist('master')
                        print(dblist)
                        if dbinfo[1]+'_'+f'{issueno}' in dblist:
                                dbinfo[1] = dbinfo[1] + '副本'
                        else:
                                dbinfo[1] = dbinfo[1]

                        # 先要生成下文件夹，这样才不会导致恢复的时候找不到文件夹
                        if account == '':
                            tempdir_restore = mkdir(f'{self._rspath}\{issueno}\{dbinfo[1]}')
                            # 恢复数据
                            restore_sql = fr'''RESTORE DATABASE [{dbinfo[1]}_{issueno}] FROM  DISK = N'{bak_dir}' WITH  FILE = {dbinfo[0]},NOUNLOAD ,STATS = 10,RECOVERY,REPLACE 
                      ,MOVE 'Ufmodel' TO '{self._rspath}\{issueno}\{dbinfo[1]}\uftdata.mdf'
                      ,MOVE 'Ufmodel_LOG' TO '{self._rspath}\{issueno}\{dbinfo[1]}\uftdata.ldf'
                      '''
                        else:
                            tempdir_restore = mkdir(f'{self._rspath}\{issueno}\{account}\{dbinfo[1]}')
                            # 恢复数据
                            restore_sql = fr'''RESTORE DATABASE [{dbinfo[1]}_{issueno}] FROM  DISK = N'{bak_dir}' WITH  FILE = {dbinfo[0]},NOUNLOAD ,STATS = 10,RECOVERY,REPLACE 
                                                ,MOVE 'Ufmodel' TO '{self._rspath}\{issueno}\{account}\{dbinfo[1]}\uftdata.mdf'
                                                ,MOVE 'Ufmodel_LOG' TO '{self._rspath}\{issueno}\{account}\{dbinfo[1]}\uftdata.ldf'
                                                '''
                        restore_sqls.append(restore_sql)
            except Exception as e:
                print(e)
                reporter0 = BaseDBfunc(report_dir).InsertResult(self._taskid, issueno, account, tasknum='01', state=0,mark='Error10')
                print('恢复失败')
                logging.warning('恢复失败，访问bak文件失败')
                return False
                # 恢复数据
            for sql in restore_sqls:
                gc.collect()
                try:
                    # con = TsDBdriver(driver=self._driver, host=self._host, uname=self._user, upwd=self._pwd, basedb='master')
                    restore_u8_bak = con.Restore_DAO_DB(sql)
                    reporter0 = BaseDBfunc(report_dir).InsertResult(self._taskid, issueno, account, tasknum='01',state=1, mark='OK')
                    logging.info(f'恢复成功，{sql}')
                except Exception as e:
                    reporter0 = BaseDBfunc(report_dir).InsertResult(self._taskid, issueno, account, tasknum='01',state=0, mark='Error10')
                    logging.warning(f'恢复失败，{sql}')
                    return False
        else:
            issueno = self._spathlist[1]
            account = self._spathlist[2]
            reporter0 = BaseDBfunc(report_dir).InsertResult(self._taskid, issueno, account, tasknum='01', state=0,mark='Error10')
            logging.warning(f'恢复失败,{issueno}|{account}，连接失败')
            return False
    def Tplus_SQL_Mode(self):
        logging.info(f'T+模式恢复')
        # 构建报告插入
        this_dir = os.getcwd()
        report_dir = this_dir + r'\report.db'
        if self.SQL_Connect():
            # step1:获取需要的信息
            bak_dir = self._spathlist[0]
            issueno = self._spathlist[1]
            account = self._spathlist[2]
            # step2:
            # 获取还原用的sql
            restore_sqls = []
            con = TsDBdriver(driver=self._driver, host=self._host, uname=self._user, upwd=self._pwd, basedb='master')
            try:
                restore_list = con.Get_bak_dblist(bak_dir)
                logical_list = con.GetTplusbaklogic(bak_dir)
                for dbinfo in restore_list:
                    gc.collect()
                 # 如果数据库重名就改掉名字
                    dblist = con.DBlist('master')
                    if dbinfo[1] in dblist:
                        dbinfo[1] = dbinfo[1] + '副本'
                    else:
                        dbinfo[1] = dbinfo[1]
                       # 先要生成下文件夹，这样才不会导致恢复的时候找不到文件夹
                        if account =='':
                            tempdir_restore = mkdir(f'{self._rspath}\{issueno}\{dbinfo[1]}')
                                    # 恢复数据
                            restore_sql = fr'''RESTORE DATABASE [{dbinfo[1]}_{issueno}] FROM  DISK = N'{bak_dir}' WITH  FILE = {dbinfo[0]},NOUNLOAD ,STATS = 10,RECOVERY,REPLACE 
                            ,MOVE '{logical_list[0]}' TO '{self._rspath}\{issueno}\{dbinfo[1]}\uftdata.mdf'
                            ,MOVE '{logical_list[1]}' TO '{self._rspath}\{issueno}\{dbinfo[1]}\uftdata.ldf'
                            '''
                        else:
                            tempdir_restore = mkdir(f'{self._rspath}\{issueno}\{account}\{dbinfo[1]}')
                            # 恢复数据
                            restore_sql = fr'''RESTORE DATABASE [{dbinfo[1]}_{issueno}] FROM  DISK = N'{bak_dir}' WITH  FILE = {dbinfo[0]},NOUNLOAD ,STATS = 10,RECOVERY,REPLACE 
                                                    ,MOVE '{logical_list[0]}' TO '{self._rspath}\{issueno}\{account}\{dbinfo[1]}\uftdata.mdf'
                                                    ,MOVE '{logical_list[1]}' TO '{self._rspath}\{issueno}\{account}\{dbinfo[1]}\uftdata.ldf'
                                                    '''
                        restore_sqls.append(restore_sql)
            except Exception as e:
                print(e)
                print('恢复失败')
                reporter0 = BaseDBfunc(report_dir).InsertResult(self._taskid, issueno, account, tasknum='01', state=0,mark='Error10')
                logging.warning(f'恢复失败，读取bak失败')
                return False
            # 恢复数据
            for sql in restore_sqls:
                gc.collect()
                try:
                    # con = TsDBdriver(driver=self._driver, host=self._host, uname=self._user, upwd=self._pwd, basedb='master')
                    restore_tplus_bak = con.Restore_DAO_DB(sql)
                    reporter0 = BaseDBfunc(report_dir).InsertResult(self._taskid, issueno, account, tasknum='01',state=1, mark='OK')
                    logging.info(f'恢复成功，{sql}')
                except Exception as e:
                    reporter0 = BaseDBfunc(report_dir).InsertResult(self._taskid, issueno, account, tasknum='01',state=0, mark='Error10')
                    logging.warning(f'恢复失败，{sql}')
                    return False
        else:
            issueno = self._spathlist[1]
            account = self._spathlist[2]
            reporter0 = BaseDBfunc(report_dir).InsertResult(self._taskid, issueno, account, tasknum='01', state=0,mark='Error10')
            logging.warning(f'恢复失败,{issueno}|{account}，连接失败')
            return False
    def Kis_SQL_Mode(self):
        # 构建报告插入
        logging.info(f'KIS恢复模式')
        this_dir = os.getcwd()
        report_dir = this_dir + r'\report.db'
        if self.SQL_Connect():
            # step1:获取需要的信息
            bak_dir = self._spathlist[0]
            issueno = self._spathlist[1].replace('-','_')
            account = self._spathlist[2]
            # step2:
            # 获取还原用的sql
            restore_sqls = []
            con = TsDBdriver(driver=self._driver, host=self._host, uname=self._user, upwd=self._pwd, basedb='master')
            try:
                restore_list = con.Get_bak_dblist(bak_dir)
                logical_list = con.GetTplusbaklogic(bak_dir)
                for dbinfo in restore_list:
                    gc.collect()
                    # 如果数据库重名就改掉名字
                    dblist = con.DBlist('master')
                    if dbinfo[1] in dblist:
                        dbinfo[1] = dbinfo[1] + '副本'
                    else:
                        dbinfo[1] = dbinfo[1]
                        # 先要生成下文件夹，这样才不会导致恢复的时候找不到文件夹
                        if account == '':
                            tempdir_restore = mkdir(f'{self._rspath}\{issueno}\{dbinfo[1]}')
                            # 恢复数据
                            restore_sql = fr'''RESTORE DATABASE [{dbinfo[1]}_{issueno}] FROM  DISK = N'{bak_dir}' WITH  FILE = {dbinfo[0]},NOUNLOAD ,STATS = 10,RECOVERY,REPLACE 
                            ,MOVE '{logical_list[0]}' TO '{self._rspath}\{issueno}\{dbinfo[1]}\aisdata.mdf'
                            ,MOVE '{logical_list[1]}' TO '{self._rspath}\{issueno}\{dbinfo[1]}\aisdata.ldf'
                            '''
                        else:
                            tempdir_restore = mkdir(f'{self._rspath}\{issueno}\{account}\{dbinfo[1]}')
                            # 恢复数据
                            restore_sql = fr'''RESTORE DATABASE [{dbinfo[1]}_{issueno}] FROM  DISK = N'{bak_dir}' WITH  FILE = {dbinfo[0]},NOUNLOAD ,STATS = 10,RECOVERY,REPLACE 
                                                    ,MOVE '{logical_list[0]}' TO '{self._rspath}\{issueno}\{account}\{dbinfo[1]}\aisdata.mdf'
                                                    ,MOVE '{logical_list[1]}' TO '{self._rspath}\{issueno}\{account}\{dbinfo[1]}\aisdata.ldf'
                                                    '''
                        restore_sqls.append(restore_sql)
            except:
                reporter0 = BaseDBfunc(report_dir).InsertResult(self._taskid, issueno, account, tasknum='01', state=0, mark='Error10')
                print('恢复失败')
                logging.warning(f'恢复失败，读取bak文件失败')
                return False
            # 恢复数据
            for sql in restore_sqls:
                gc.collect()
                try:
                    # con = TsDBdriver(driver=self._driver, host=self._host, uname=self._user, upwd=self._pwd,
                    #                  basedb='master')
                    restore_kis_bak = con.Restore_DAO_DB(sql)
                    reporter0 = BaseDBfunc(report_dir).InsertResult(self._taskid, issueno, account, tasknum='01',state=1, mark='OK')
                    logging.info(f'恢复成功，{sql}')
                except Exception as e:
                    reporter0 = BaseDBfunc(report_dir).InsertResult(self._taskid, issueno, account, tasknum='01', state=0, mark='Error10')
                    logging.warning(f'恢复失败，{sql}')
                    return False
        else:
            issueno = self._spathlist[1]
            account = self._spathlist[2]
            reporter0 = BaseDBfunc(report_dir).InsertResult(self._taskid, issueno, account, tasknum='01', state=0,mark='Error10')
            logging.warning(f'恢复失败,{issueno}|{account}，连接失败')
            return False

# if __name__=='__main__':
#     driver ='{SQL Server}'
#     host ='127.0.0.1'
#     user = 'sa'
#     pwd = '123'
#     sourcepath = [['D:\\自动化处理导账\\T+\\HKJ-550901\\1六安市臻天然宠物食品股份有限公司20230825134956.bak', 'HKJ-550901', ''], ['D:\\自动化处理导账\\T+\\HKJ-550901\\2六安市臻天然宠物食品股份有限公司20230825135040.bak', 'HKJ-550901', ''], ['D:\\自动化处理导账\\T+\\HKJ-550901\\3六安市臻天然宠物食品股份有限公司20230825135124.bak', 'HKJ-550901', ''], ['D:\\自动化处理导账\\T+\\YDZCW-552431\\600005明辉电气20230720152721.bak', 'YDZCW-552431', ''], ['D:\\自动化处理导账\\T+\\YDZCW-553171\\2内蒙古鼎增咨询服务有限责任公司20230901115147.bak', 'YDZCW-553171', ''], ['D:\\自动化处理导账\\T+\\YDZCW-553171\\6内蒙古易恒国际贸易有限责任公司（使用）20230901115309.bak', 'YDZCW-553171', '']]
#     for source in sourcepath:
#         restorepath = 'D:\\temp'
#         keydict = {"T+":'T+'
#         }
#         mode = 'T+'
#         a = DBRestorer(mode,driver,host,user,pwd,source,restorepath,keydict)

