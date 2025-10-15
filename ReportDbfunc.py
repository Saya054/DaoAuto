import sqlite3,sys
from basicFunc import *


class BaseDBfunc(object):
    def __init__(self,dbfile):
        # dbname包含了路径的
        self._dbfile = dbfile
        self._conn = None
        self._ReConnect()
    def _ReConnect(self):
        if not self._conn:
            try:
                self._conn = sqlite3.connect(self._dbfile,check_same_thread=False)
            except Exception as ex:
                ex_type, ex_val, ex_stack = sys.exc_info()
                return ex_val
        else:
            pass
    def __del__(self):
        if self._conn:
            self._conn.close()
            self._conn = None
    def _NewCursor(self):
        if self._conn is None:
            return False
        else:
            cur = self._conn.cursor()
            if cur:
                return cur
            else:
                print("#Error# Get New Cursor Failed")
                return False
    def _DelCursor(self, cur):
        if cur:
            cur.close()
        # 检查sql语句
    def PermitedUpdateSql(self, sql):
        rt = True
        lrsql = sql.lower()
        sql_elems = lrsql.strip().split()
        # 判断sql单词个数
        if len(sql_elems) < 3:
            rt = False
        elif sql_elems[0] == 'update':
            if 'set' not in sql_elems:
                rt = False
            else:
                rt = True
        elif sql_elems[0] == 'delete':
            if 'from' not in sql_elems:
                rt = False
            else:
                rt = True
        elif sql_elems[0] == 'insert':
            if sql_elems[1] != 'into':
                rt = False
            else:
                rt = True
        return rt
    # 导出结果
    def Export(self, sql, file_name, colfg='||'):
        rt = self.Query(sql)
        if rt:
            with open(file_name, 'a') as fd:
                for row in rt:
                    ln_info = ''
                    for col in row:
                        ln_info += str(col) + colfg
                    ln_info += '\n'
                    fd.write(ln_info)
    # 查询
    def Query(self, sql, nStart=0, nNum=-1):
        rt = []
        cur = self._NewCursor()
        if not cur:
            return False
        cur.execute(sql)
        if (nStart == 0) and (nNum == 1):
            rt.append(cur.fetchone())
        else:
            rs = cur.fetchall()
            if nNum == -1:
                rt.extend(rs[nStart:])
            else:
                rt.extend(rs[nStart:nStart + nNum])
        self._DelCursor(cur)
        return rt
    # 更新
    def Exec(self, sql):
        rt = None
        cur = self._NewCursor()
        conn = self._conn
        if not cur:
            return rt
        if not self.PermitedUpdateSql(sql):
            return rt
        try:
            cur.execute(sql)
            conn.commit()
            # row = cur.rowcount
        except Exception as ex:
            ex_type, ex_val, ex_stack = sys.exc_info()
            return ex_val
        self._DelCursor(cur)
        # print('ok') 调试语句是否成功用的标记
        # print(cur.rowcount)
        if cur.rowcount > 0:
            return True
        elif cur.rowcount == 0 and ('update' in sql or 'insert' in sql):
            return False
        else:
            return True
    # 关闭游标
    def Exit(self):
        con = self._conn
        con.close()
    #独立功能
    '''
    初始化创建database
    '''
    def CreateTaskTB(self):
        con = self._conn
        if con:
            # 构建新的sql，通过修改文件位置保证物理文件不重复
            sql = f'''create table Task( id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
            taskid varchar(255) not null
            )
                      '''
            try:
                cur = con.cursor()
                cur.execute(sql)
                con.commit()  # 记住 commit
                cur.close()
                return True
            except Exception as e:
                cur.close()
                res = str(e)
                return f'创建失败，失败原因为 {e}'
        else:
            return 'Unconnect'
    def CreateIssueTB(self):
        con = self._conn
        if con:
            # 构建新的sql，通过修改文件位置保证物理文件不重复
            sql = f'''create table Issue( id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                    taskid varchar(255),	
                    issueno varchar(20))
                      '''
            try:
                cur = con.cursor()
                cur.execute(sql)
                con.commit()  # 记住 commit
                # time.sleep(5)
                cur.close()
                return True
            except Exception as e:
                cur.close()
                res = str(e)
                return f'创建失败，失败原因为 {e}'
        else:
            return 'Unconnect'
    def CreateAccountTB(self):
        con = self._conn
        if con:
            # 构建新的sql，通过修改文件位置保证物理文件不重复
            sql = f'''create table Account( id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL	
                          ,taskid varchar(255),	
                         issueno varchar(20),
                         account varchar(255))
                            '''
            try:
                cur = con.cursor()
                cur.execute(sql)
                con.commit()  # 记住 commit
                # time.sleep(5)
                cur.close()
                return True
            except Exception as e:
                cur.close()
                res = str(e)
                return f'创建失败，失败原因为 {e}'
        else:
            return 'Unconnect'
    def CreateActionTB(self):
        con = self._conn
        if con:
            # 构建新的sql，通过修改文件位置保证物理文件不重复
            sql = f'''create table Action( id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL	
                         ,tasknum varchar(10),
                         taskname varchar(20))
                           '''
            try:
                cur = con.cursor()
                cur.execute(sql)
                con.commit()  # 记住 commit
                # time.sleep(5)
                cur.close()
                return True
            except Exception as e:
                cur.close()
                res = str(e)
                return f'创建失败，失败原因为 {e}'
        else:
            return 'Unconnect'
    def CreateResultTB(self):
        con = self._conn
        if con:
            # 构建新的sql，通过修改文件位置保证物理文件不重复
            sql = f'''create table Result( id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL	
                         ,taskid varchar(255),
                         issueno varchar(20),
                         account varchar(120),
                         tasknum varchar(10),
                         state bit,
                         mark varchar(20))
                           '''
            try:
                cur = con.cursor()
                cur.execute(sql)
                con.commit()  # 记住 commit
                # time.sleep(5)
                cur.close()
                return True
            except Exception as e:
                cur.close()
                res = str(e)
                return f'创建失败，失败原因为 {e}'
        else:
            return 'Unconnect'
    def InsertActionTB(self):
        con = self._conn
        if con:
            sql1 = f'''insert into Action(id,tasknum,taskname)
            values('1','01','恢复')'''
            sql2 = f'''insert into Action(id,tasknum,taskname)
                        values('2','02','采集')'''
            sql3= f'''insert into Action(id,tasknum,taskname)
                        values('3','03','转换')'''
            try:
                cur = con.cursor()
                cur.execute(sql1)
                cur.execute(sql2)
                cur.execute(sql3)
                con.commit()  # 记住 commit
                cur.close()
                return True
            except Exception as e:
                cur.close()
                res = str(e)
                return f'插入失败，失败原因为 {e}'
        else:
            return 'Unconnect'
    def DeleteTB(self,tbname):
        con = self._conn
        if con:
            sql = f'''delete from {tbname}
                             '''
            try:
                cur = con.cursor()
                cur.execute(sql)
                con.commit()  # 记住 commit
                # time.sleep(5)
                cur.close()
                return True
            except Exception as e:
                cur.close()
                res = str(e)
                return f'清空失败，失败原因为 {e}'
        else:
            return 'Unconnect'
    def getReport(self,keyword,data):
        con = self._conn
        if con:
            allowed_fields = {'taskid', 'issueno', 'account', 'tasktype', 'statetype', 'marktype'}
            if keyword not in allowed_fields:
                return None
            base_sql = '''select taskid,issueno,account,
            (case tasknum when '01' then '恢复' when '02' then '采集' ELSE '转换' END) as tasktype,
            (case state when 1 then '成功' ELSE '失败' END) as statetype,
            (case mark when 'Error0' then '打开失败' when 'Error1' then '登录失败' when
            'Error2' then '选择模式失败' when 'Error3' then '填写信息失败' when 'Error4' then
            '测试数据库连接失败' when 'Error5' then '读取数据失败' when 'Error6' then '读取年度失败' when
            'Error7' then '采集失败' when 'Error8' then '转换失败' when 'OK' then '成功' when 'Error10' then '恢复失败' ELSE '异常状态' END) as marktype  
            from Result'''
            sql = f'''select * from ({base_sql}) as report_view
            where {keyword} like ?
            order by taskid DESC'''
            pattern = f'%{data}%'
            try:
                cur = con.cursor()
                cur.execute(sql, (pattern,))
                rs = cur.fetchall()
                con.commit()  # 记住 commit
                if len(rs) > 0:
                    rd = tuple2listsqlite(rs)
                    cur.close()
                    return rd
                else:
                    cur.close()
                    return None
            except Exception as e:
                cur.close()
                res = str(e)
                return f'获取失败，失败原因为 {e}'
        else:
            return None
    def InsertTask(self,taskid):
        con = self._conn
        if con:
            sql = f'''insert into Task(taskid)
              values('{taskid}')
                        '''
            try:
                cur = con.cursor()
                cur.execute(sql)
                con.commit()  # 记住 commit
                cur.close()
                return True
            except Exception as e:
                cur.close()
                res = str(e)
                return f'插入失败，失败原因为 {e}'
        else:
            return 'Unconnect'
    def InsertIssue(self,taskid,issueno):
        con = self._conn
        if con:
            sql = f'''insert into Issue(taskid,issueno)
              values('{taskid}','{issueno}')
                        '''
            try:
                cur = con.cursor()
                cur.execute(sql)
                con.commit()  # 记住 commit
                cur.close()
                return True
            except Exception as e:
                cur.close()
                res = str(e)
                return f'插入失败，失败原因为 {e}'
        else:
            return 'Unconnect'
    def InsertAcct(self,taskid,issueno,account):
        con = self._conn
        if con:
            sql = f'''insert into Account(taskid,issueno,account)
              values('{taskid}','{issueno}','{account}')
                        '''
            try:
                cur = con.cursor()
                cur.execute(sql)
                con.commit()  # 记住 commit
                cur.close()
                return True
            except Exception as e:
                cur.close()
                res = str(e)
                return f'插入失败，失败原因为 {e}'
        else:
            return 'Unconnect'
    def InsertResult(self,taskid,issueno,account,tasknum,state,mark):
        con = self._conn
        if con:
            sql = f'''insert into Result(taskid,issueno,account,tasknum,state,mark)
              values('{taskid}','{issueno}','{account}','{tasknum}','{state}','{mark}')
                        '''
            try:
                cur = con.cursor()
                cur.execute(sql)
                con.commit()  # 记住 commit
                cur.close()
                return True
            except Exception as e:
                cur.close()
                res = str(e)
                return f'插入失败，失败原因为 {e}'
        else:
            return 'Unconnect'

if __name__  == '__main__':
    file = 'report.db'
    A = BaseDBfunc(file)
    # c = A.InsertResult('123','T3-123456','001','01',1,'OK')
    b = A.getReport('taskid','123')
    # print(c,type(c))
    print(b,type(b))
