import pyodbc,pymssql
import os,sys,time
import logging
from basicFunc import tuple2list,repath,tuple2listodbc
from FileFunctions import mkdir

class TsDBdriver(object):
    # 基础属性，加入一个驱动版本的值，self._dver
    def __init__(self,driver,host,uname,upwd,basedb):
        self._dver = driver
        self._hst  = host
        self._unm  = uname
        self._pwd  = upwd
        self._odb  = basedb
        self._conn  = None
        self._ReConnect()
    def _ReConnect(self):
        if self._dver == 'pymssql driver':
            if not self._conn:
                try:
                    self._conn = pymssql.connect(host=self._hst, database=self._odb, user=self._unm,password=self._pwd, charset='utf8')
                except Exception as ex:
                    ex_type, ex_val, ex_stack = sys.exc_info()
                    return ex_val
            else:
                pass
        else:
            if not self._conn:
                try:
                    self._conn = pyodbc.connect(driver=self._dver, server=self._hst, user=self._unm,password=self._pwd, database=self._odb, autocommit=True)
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
        if self._dver =='pymssql driver':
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
        else:
            if not cur:
                return False
            self._conn.autocommit = True
            cur.execute(sql)
            try:
                rows = cur.fetchall()
            except:
                rows = None
                # this section will only return the last result from the query
                while cur.nextset():
                    try:
                        rows = cur.fetchall()
                    except Exception as e:
                        print("Skipping non rs message: {}".format(e))
                    continue
            ro = rows
            self._conn.autocommit = False
            if (nStart == 0) and (nNum == 1):
                rt.append(rows)
            else:
                rs = ro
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
        if TsDBdriver.PermitedUpdateSql(self, sql) == False:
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
    #功能1： 检查数据是否能连接
    def SQLcon(self):
        if self._dver == 'pymssql driver':
            try:
                con = pymssql.connect(host=self._hst, database=self._odb, user=self._unm,password=self._pwd, charset='utf8')
                return True
            except Exception as e:
                return False
        else:
            try:
                con = pyodbc.connect(driver=self._dver, server=self._hst, user=self._unm, password=self._pwd,database=self._odb, autocommit=True)
                return True
            except Exception as e:
                print(e)
                return False
    # 功能2：查看是否存在某个数据库
    def ExistcheckDb(self, dbname):
        logging.info(f'**检测{dbname}是否存在数据列表中')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                con.autocommit(True)
                cur = con.cursor()
                sqlcheck = f"select * from sysdatabases where name = '{dbname}'"
                try:
                    cur.execute(sqlcheck)
                    rs = cur.fetchall()
                    con.autocommit(False)
                    cur.close()
                    if rs == []:
                        return False
                    else:
                        return True
                except Exception as e:
                    logging.error(f'**检测{dbname}是否存在数据列表中失败')
                    return (str(e))
                logging.info(f'**检测{dbname}是否存在数据列表中成功')
            else:
                logging.warning(f'**检测{dbname}是否存在数据列表过程中，数据库连接中断')
                return 'Unconnect'
        else:
            if con:
                cur = con.cursor()
                sqlcheck = f"select * from sysdatabases where name = '{dbname}'"
                try:
                    cur.execute(sqlcheck)
                    rs = cur.fetchall()
                    if rs == []:
                        return False
                    else:
                        return True
                except Exception as e:
                    logging.error(f'**检测{dbname}是否存在数据列表中失败')
                    return (str(e))
                logging.info(f'**检测{dbname}是否存在数据列表中成功')
            else:
                logging.warning(f'**检测{dbname}是否存在数据列表过程中，数据库连接中断')
                return 'Unconnect'
    #功能3： 检查是否重复
    def RepeatDB(self, dbname):
        logging.info(f'**检测数据库{dbname}是否重名')
        con = self._conn
        if self._dver =='pymssql driver':
            if con:
                rt = []
                sqlcheck = f"select * from sysdatabases where name = '{dbname}'"
                try:
                    cur = con.cursor()
                    con.autocommit(True)
                    cur.execute(sqlcheck)
                    rs = cur.fetchall()
                    con.autocommit(False)
                    cur.close()
                    rt.append(rs)
                    logging.info(f'**检测数据库{dbname}是否重名成功')
                except Exception as e:
                    logging.error(f'**检测数据库{dbname}是否重名失败，原因为:{e}')
                    return (str(e))
                logging.info(f'**检测数据库{dbname}是否重名结束')
                return rt
            else:
                logging.warning(f'**检测数据库{dbname}重名，途中连接中断')
                return 'Unconnect'
        else:
            if con:
                sqlcheck = f"select * from sysdatabases where name = '{dbname}'"
                try:
                    cur = con.cursor()
                    con.autocommit = True
                    cur.execute(sqlcheck)
                    rs = cur.fetchall()
                    con.autocommit = False
                    cur.close()
                    return rs
                    # logging.info(f'**检测数据库{dbname}是否重名成功')
                except Exception as e:
                    # logging.error(f'**检测数据库{dbname}是否重名失败，原因为:{e}')
                    return (str(e))
                    # logging.info(f'**检测数据库{dbname}是否重名结束')
            else:
                    # logging.warning(f'**检测数据库{dbname}重名，途中连接中断')
                return 'Unconnect'
    #功能4 加载全部的表名字
    def GetAlltb(self, dbname):
        logging.info(f'**获取数据库{dbname}所有的表名字')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                con.autocommit(True)
                cur = con.cursor()
                sql = f'''use [{dbname}]
                    select name from sys.objects  where type='U' order by name '''
                cur.execute(sql)
                rs = cur.fetchall()
                tb = tuple2list(rs)
                cur.close()
                logging.info(f'**获取数据库{dbname}所有的表名字成功')
                return tb
            else:
                logging.warning(f'**获取数据库{dbname}所有的表名字失败，数据库连接中断')
                return 'Unconnect'
        else:
            # 特别注意odbc不能随便用fetchall
            if con:
                cur = con.cursor()
                sql = f'''SET NOCOUNT ON;use [{dbname}];
                        select name from sys.objects  where type='U' order by name'''
                cur.execute(sql)
                rows = None
                # this section will only return the last result from the query
                while cur.nextset():
                    try:
                        rows = cur.fetchall()
                    except Exception as e:
                        print("Skipping non rs message: {}".format(e))
                    continue
                rs = rows
                tb = tuple2listodbc(rs)
                cur.close()
                logging.info(f'**获取数据库{dbname}所有的表名字成功')
                return tb
            else:
                logging.warning(f'**获取数据库{dbname}所有的表名字失败，数据库连接中断')
                return 'Unconnect'
    # 功能5 获取全部的数据库名字
    def DBlist(self,dbname):
        logging.info('**获取数据列表开始')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                sql = f'''SET NOCOUNT ON;
            use {dbname};
            select name from sysdatabases order by name
                '''
                con.autocommit(True)
                cur = con.cursor()
                cur.execute(sql)
                rt = cur.fetchall()
                dblist = tuple2list(rt)
                logging.info('**获取数据列表成功')
                return dblist
            else:
                logging.warning(f'**获取数据列表字失败，数据库连接中断')
                return 'Unconnect'
        else:
            if con:
                sql = f'''SET NOCOUNT ON;
                use {dbname};
                select name from sys.databases order by name'''
                cur = con.cursor()
                cur.execute(sql)
                rows = None
                # this section will only return the last result from the query
                while cur.nextset():
                    try:
                        rows = cur.fetchall()
                    except Exception as e:
                        print("Skipping non rs message: {}".format(e))
                    continue
                rs = rows
                db = tuple2listodbc(rs)
                cur.close()
                logging.info(f'**获取数据列表成功')
                return db
            else:
                logging.warning(f'**获取数据列表失败，数据库连接中断')
                return 'Unconnect'
    #功能5 备份数据库
    def BackupDB(self,dbname,backpath):
        con = self._conn
        if self._dver == 'pymssql driver':
            logging.info(f'**备份数据库{dbname}')
            if con:
                # 备份数据库的脚本(with format是关键,是覆盖备份,如果有同名备份的话会被覆盖)
                sql = f"backup database {dbname} to disk='{backpath}' with format"
                try:
                    cur = con.cursor()
                    con.autocommit(True)
                    cur.execute(sql)
                    con.autocommit(False)
                    cur.close()
                    logging.info(f'**备份数据库{dbname}成功')
                    return True
                except Exception as e:
                    con.autocommit(False)
                    cur.close()
                    res = str(e)
                    logging.error(f'**备份数据库{dbname}失败，失败原因为{e}')
                    return res
            else:
                logging.warning(f'**备份数据库{dbname}，备份路径非法')
                return 'Unconnect'
        else:
            sql = f"backup database {dbname} to disk = '{backpath}' with format"
            if con:
                try:
                    cur = con.cursor()
                    cur.execute(sql)
                    con.commit()
                    time.sleep(3)
                    # row = cur.rowcount
                    return True
                except Exception as ex:
                    ex_type, ex_val, ex_stack = sys.exc_info()
                    return ex_val
                self._DelCursor(cur)
            else:
                return 'Unconnect'
    #功能6：还原数据库
    def RestoreDB(self, filename, dbname, oldlogiclist, newlogiclist):
        # logging.info(f'**还原数据库{dbname}')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                # 构建新的sql，通过修改文件位置保证物理文件不重复
                sql = f'''RESTORE DATABASE [{dbname}] FROM DISK = N'{filename}' WITH Replace,stats = 10
                       ,move '{oldlogiclist[0]}' to '{newlogiclist[0]}'
                       ,move '{oldlogiclist[1]}' to '{newlogiclist[1]}'
                       '''              # 检查同名数据库是否存在
                if self.RepeatDB(dbname) == [[]]:
                    try:
                        cur = con.cursor()
                        con.autocommit(True)
                        cur.execute(sql)
                        con.autocommit(False)
                        cur.close()
                        logging.info(f'**还原数据库{dbname}成功')
                        return True
                    except Exception as e:
                        con.autocommit(False)
                        cur.close()
                        res = str(e)
                        logging.error(f'**还原数据库{dbname}失败，失败原因为{e}')
                        raise Exception('恢复失败')
                else:
                    logging.warning(f'**还原数据库{dbname}失败，列表里有重名数据库')
                    return False
            else:
                logging.warning(f'**还原数据库{dbname}，途中数据库连接中断')
                return 'Unconnect'
        else:
            if con:
                # 构建新的sql，通过修改文件位置保证物理文件不重复
                sql = f'''RESTORE DATABASE [{dbname}] FROM DISK = N'{filename}' WITH Recovery,Replace,stats = 10
                ,move '{oldlogiclist[0]}' to '{newlogiclist[0]}'
                ,move '{oldlogiclist[1]}' to '{newlogiclist[1]}'
                '''
                # 检查同名数据库是否存在
                # print('repeat',self.RepeatDB(dbname))
                if self.RepeatDB(dbname) == [[]] or self.RepeatDB(dbname) == []:
                    try:
                        # 执行备份
                        cur = con.cursor()
                        con.autocommit = True
                        cur.execute(sql)
                        # 这一步很重要是还原语句执行后等待有返回结果操作，如果没有这一步，还原的数据库会一直显示状态为正在还原\
                        # (题外话：当时就是没有写这一步导致浪费了我一上午时间在测试这个一直显示数据库状态为正在还原中)
                        while cur.nextset():
                            pass
                        print("还原执行完成")
                        con.commit()  # 记住 commit
                        time.sleep(5)
                        cur.close()
                        # logging.info(f'**还原数据库{dbname}成功')
                        con.autocommit = False
                        return True
                    except Exception as e:
                        con.autocommit = False
                        cur.close()
                        res = str(e)
                        # logging.error(f'**还原数据库{dbname}失败，失败原因为{e}')
                        raise Exception('恢复失败')
                else:
                    # logging.warning(f'**还原数据库{dbname}失败，列表里有重名数据库')
                    return False
            else:
                # logging.warning(f'**还原数据库{dbname}，途中数据库连接中断')
                return 'Unconnect'
    #功能8：删除数据库
    def DeleteDB(self, dbname):
        # logging.info(f'**删除数据库{dbname}')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                sqlonly = f'ALTER DATABASE [{dbname}] SET  SINGLE_USER WITH ROLLBACK IMMEDIATE'
                sql = f'''
                          USE master 
                          DROP DATABASE {dbname}
                           '''
                if self.RepeatDB(dbname) != [[]]:
                    try:
                        cur = con.cursor()
                        con.autocommit(True)
                        cur.execute(sqlonly)
                        time.sleep(3)
                        cur.execute(sql)
                        while cur.nextset():
                            pass
                        con.autocommit(False)
                        cur.close()
                        logging.info(f'**删除数据库{dbname}成功')
                        return True
                    except Exception as e:
                        con.autocommit(False)
                        cur.close()
                        res = self.ErrorMark(str(e))
                        logging.error(f'**删除数据库{dbname}，失败原因为{e}')
                        return res
                else:
                    logging.warning(f'**删除数据库{dbname}结束，数据库列表中没有同名数据库')
                    return False
            else:
                logging.warning(f'**删除数据库{dbname}失败，数据库连接中断')
                return 'Unconnect'

        else:
            if con:
                sqlonly = f'ALTER DATABASE [{dbname}] SET  SINGLE_USER WITH ROLLBACK IMMEDIATE'
                sql = f'''
                      USE master 
                      DROP DATABASE {dbname}
                       '''
                if self.RepeatDB(dbname) == [[]] or self.RepeatDB(dbname) == []:
                    # logging.warning(f'**删除数据库{dbname}结束，数据库列表中没有同名数据库')
                    return False
                else:
                    try:
                        cur = con.cursor()
                        con.autocommit = True
                        cur.execute(sqlonly)
                        time.sleep(3)
                        cur.execute(sql)
                        while cur.nextset():
                            pass
                        con.autocommit = False
                        cur.close()
                        # logging.info(f'**删除数据库{dbname}成功')
                        return True
                    except Exception as e:
                        con.autocommit = False
                        cur.close()
                        res = self.ErrorMark(str(e))
                        # logging.error(f'**删除数据库{dbname}，失败原因为{e}')
                        return res
            else:
                logging.warning(f'**删除数据库{dbname}失败，数据库连接中断')
                return 'Unconnect'

    def initDeleteDB(self):
        # logging.info(f'**删除数据库{dbname}')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                sql = f'''
declare  cur  cursor  
read_only 
 for select name from master..sysdatabases   where  name  not in ('master','model','msdb','tempdb','abc200501200512','jixiaoDB','recallDB','ReportServer','ReportServerTempDB','UserDB','zssys')
 declare @name varchar(40), @sql  varchar(1000) 
 open cur 
 fetch next from cur into @name  
 while (@@fetch_status = 0) 
 begin  
 set @sql = ' drop database  '  +  '[' + @name + ']'  
 exec  (@sql) 
 fetch next from cur into  @name  
 end  
 close  cur 
 '''
                try:
                    cur = con.cursor()
                    con.autocommit(True)
                    cur.execute(sql)
                    # while cur.nextset():
                    #     pass
                    con.autocommit(False)
                    cur.close()
                    return True
                except Exception as e:
                    con.autocommit(False)
                    cur.close()
                    res = str(e)
                    return res
            else:
                return 'Unconnect'
        else:
            if con:
                sql = f'''
                declare  cur  cursor  
                read_only 
                 for select name from master..sysdatabases   where  name  not in ('master','model','msdb','tempdb','abc200501200512','jixiaoDB','recallDB','ReportServer','ReportServerTempDB','UserDB','zssys')
                 declare @name varchar(40), @sql  varchar(1000) 
                 open cur 
                 fetch next from cur into @name  
                 while (@@fetch_status = 0) 
                 begin  
                 set @sql = ' drop database  '  +  '[' + @name + ']'  
                 exec  (@sql) 
                 fetch next from cur into  @name  
                 end  
                 close  cur 
                 '''
                try:
                    cur = con.cursor()
                    con.autocommit = True
                    cur.execute(sql)
                    print(1)
                    # while cur.nextset():
                    #     pass
                    con.autocommit = False
                    cur.close()
                    return True
                except Exception as e:
                    con.autocommit = False
                    cur.close()
                    res = str(e)
                    return res
            else:
                return 'Unconnect'
    #功能9： 分离数据库
    def detachDB(self, dbname):
        logging.info(f'**分离{dbname}')
        con = self._conn
        if  self._dver == 'pymssql driver':
            if con:
                try:
                    con.autocommit(True)
                    cur = con.cursor()
                    sql = f'''
                    use master
                    exec sp_detach_db [{dbname}]
                    '''
                    cur.execute(sql)
                    cur.close()
                    logging.info(f'**分离{dbname}成功')
                    return True
                except Exception as e:
                    logging.error(f'**分离{dbname}失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**分离{dbname}失败，数据库连接中断')
                return 'Unconnect'
        else:
            if con:
                try:
                    cur = con.cursor()
                    sql = f'''
                    use master
                    exec sp_detach_db [{dbname}]
                    '''
                    con.autocommit = True
                    cur.execute(sql)
                    con.commit()
                    cur.close()
                    con.autocommit = False
                    logging.info(f'**分离{dbname}成功')
                    return True
                except Exception as e:
                    con.autocommit = False
                    logging.error(f'**分离{dbname}失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**分离{dbname}失败，数据库连接中断')
                return 'Unconnect'
    #功能10： 附加数据库(还是有文件权限问题）
    def AttachDB(self,dbname,oldlogfilelist):
        logging.info(f'**附加{dbname}')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                try:
                    con.autocommit(True)
                    cur = con.cursor()
                    sql = f'''CREATE DATABASE [{dbname}] ON 
                    ( FILENAME = N'{oldlogfilelist[0]}' ),
                    ( FILENAME = N'{oldlogfilelist[1]}' )
                    FOR ATTACH;
                           '''
                    cur.execute(sql)
                    RC = cur.rowcount
                    while cur.nextset():
                        pass
                    cur.close()
                    logging.info(f'**附加{dbname}成功')
                    return True
                except Exception as e:
                    # print(e)
                    logging.error(f'**附加{dbname}失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**附加{dbname}失败，数据库连接中断')
                return 'Unconnect'
        else:
            if con:
                try:
                    cur = con.cursor()
                    sql = f'''CREATE DATABASE [{dbname}] ON 
                    ( FILENAME = N'{oldlogfilelist[0]}' ),
                    ( FILENAME = N'{oldlogfilelist[1]}' )
                    FOR ATTACH;
                    '''
                    # print(sql)
                    con.autocommit = True
                    cur.execute(sql)
                    RC = cur.rowcount
                    while cur.nextset():
                        pass
                    cur.close()
                    con.autocommit = False
                    logging.info(f'**附加{dbname}成功')
                    return True
                except Exception as e:
                    con.autocommit = False
                    logging.error(f'**附加{dbname}失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**附加{dbname}失败，数据库连接中断')
                return 'Unconnect'
    #功能11：获取数据库列表里的物理文件位置
    def GetLogicallist(self, dbname):
        logging.info(f'**获取{dbname}的物理文件位置')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                con.autocommit(True)
                cur = con.cursor()
                # 核心点就在逻辑文件可能会出现和现有数据库重复的情况
                sql = f'''
                use master
                select ltrim(rtrim(filename)) from [{dbname}]..sysfiles where charindex('MDF',filename)>0  or charindex('LDF',filename)>0        
                '''
                try:
                    cur.execute(sql)
                    rt = cur.fetchall()
                    rs = [rt[0][0], rt[1][0]]
                    con.autocommit(False)
                    cur.close()
                    logging.info(f'**获取{dbname}的物理文件位置成功')
                    return rs
                except Exception as e:
                    logging.error(f'**获取{dbname}的物理文件位置失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**获取{dbname}的物理文件位置失败，数据库连接中断')
                return 'Unconnect'
        else:
            if con:
                con.autocommit = True
                cur = con.cursor()
                # 核心点就在逻辑文件可能会出现和现有数据库重复的情况
                sql = f'''
                use master
                select ltrim(rtrim(filename)) from [{dbname}]..sysfiles where charindex('MDF',filename)>0  or charindex('LDF',filename)>0        
                '''
                try:
                    cur.execute(sql)
                    rows = None
                    # this section will only return the last result from the query
                    while cur.nextset():
                        try:
                            rows = cur.fetchall()
                        except Exception as e:
                            print("Skipping non rs message: {}".format(e))
                        continue
                    rs = rows
                    rt = tuple2listodbc(rs)
                    rl = [rt[0], rt[1]]
                    con.autocommit = False
                    cur.close()
                    logging.info(f'**获取{dbname}的物理文件位置成功')
                    return rl
                except Exception as e:
                    logging.error(f'**获取{dbname}的物理文件位置失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**获取{dbname}的物理文件位置失败，数据库连接中断')
                return 'Unconnect'
    def GetTplusbaklogic(self,bakdir):
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                con.autocommit(True)
                cur = con.cursor()
                dbfile = bakdir
                dbfile = os.path.abspath(dbfile)
                # 核心点就在逻辑文件可能会出现和现有数据库重复的情况
                sql = f"RESTORE FILELISTONLY from disk='{dbfile}'"
                try:
                    cur.execute(sql)
                    rt = cur.fetchall()
                    rs = [rt[0][0], rt[1][0]]
                    con.autocommit(False)
                    cur.close()
                    return rs
                except Exception as e:
                    return False
            else:
                return 'Unconnect'
        else:
            if con:
                con.autocommit = True
                cur = con.cursor()
                # 核心点就在逻辑文件可能会出现和现有数据库重复的情况
                dbfile = bakdir
                dbfile = os.path.abspath(dbfile)
                sql = f"RESTORE FILELISTONLY from disk='{dbfile}'"
                try:
                    cur.execute(sql)
                    rows = None
                    rows = cur.fetchall()
                    rs = rows
                    rt = tuple2listodbc(rs)
                    rl = [rt[0], rt[1]]
                    con.autocommit = False
                    cur.close()
                    return rl
                except Exception as e:
                    return False
    #功能12：获取bak中的physical名字
    def GetbakLogic(self, dbname, dbpath):
        logging.info(f'**获取{dbpath}的{dbname}的数据逻辑文件位置')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                con.autocommit(True)
                cur = con.cursor()
                dbfile = dbpath + '\\' + dbname
                dbfile = os.path.abspath(dbfile)
                # 核心点就在逻辑文件可能会出现和现有数据库重复的情况
                sql = f"RESTORE FILELISTONLY from disk='{dbfile}'"
                try:
                    cur.execute(sql)
                    rt = cur.fetchall()
                    rs = [rt[0][0], rt[1][0]]
                    con.autocommit(False)
                    cur.close()
                    logging.info(f'**获取{dbpath}的{dbname}的数据物理名字成功')
                    return rs
                except Exception as e:
                    logging.error(f'**获取{dbpath}的{dbname}的数据物理名字失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**获取{dbpath}的{dbname}的数据物理名字失败，数据库连接中断')
                return 'Unconnect'
        else:
            if con:
                con.autocommit = True
                cur = con.cursor()
                # 核心点就在逻辑文件可能会出现和现有数据库重复的情况
                dbfile = dbpath + '\\' + dbname
                dbfile = os.path.abspath(dbfile)
                sql = f"RESTORE FILELISTONLY from disk='{dbfile}'"
                try:
                    cur.execute(sql)
                    rows = None
                    rows = cur.fetchall()
                    rs = rows
                    rt = tuple2listodbc(rs)
                    rl = [rt[0], rt[1]]
                    con.autocommit = False
                    cur.close()
                    logging.info(f'**获取{dbname}的物理名字位置成功')
                    return rl
                except Exception as e:
                    logging.error(f'**获取{dbname}的物理名字位置失败，失败原因为{e}')
                    return False
    #功能13：检测数据库损坏
    def DBCC(self,dbname):
        rt = []
        cur = self._NewCursor()
        conn = self._conn
        if self._dver == 'pymssql driver':
            if not cur:
                return '无法访问数据库'
            else:
                try:
                    cur.execute(f"SET NOCOUNT ON;dbcc checkdb('{dbname}')")
                    conn.commit()
                except Exception as ex:
                    ex_type, ex_val, ex_stack = sys.exc_info()
                    return False
                return True
        else:
            if not cur:
                return '无法访问数据库'
            else:
                try:
                    cur.execute(f"SET NOCOUNT ON;dbcc checkdb('{dbname}')")
                    conn.commit()
                except Exception as ex:
                    ex_type, ex_val, ex_stack = sys.exc_info()
                    return False
                return True
    #定制功能1：获取T+系统库列表
    def SysDBlist(self, dbname):
        logging.info('**获取系统库数据列表开始')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                sql = f'''SET NOCOUNT ON;
               use {dbname};
               select name from sysdatabases where name like 'UFTSYSTEM%' order by name
                   '''
                con.autocommit(True)
                cur = con.cursor()
                cur.execute(sql)
                rt = cur.fetchall()
                dblist = tuple2list(rt)
                logging.info('**获取系统库数据列表成功')
                return dblist
            else:
                logging.warning(f'**获取系统库数据列表失败，数据库连接中断')
                return 'Unconnect'
        else:
            if con:
                sql = f'''SET NOCOUNT ON;
                   use {dbname};
                   select name from sys.databases where name like 'UFTSYSTEM%' order by name'''
                cur = con.cursor()
                cur.execute(sql)
                rows = None
                # this section will only return the last result from the query
                while cur.nextset():
                    try:
                        rows = cur.fetchall()
                    except Exception as e:
                        print("Skipping non rs message: {}".format(e))
                    continue
                rs = rows
                db = tuple2listodbc(rs)
                cur.close()
                logging.info(f'**获取系统库数据列表成功')
                return db
            else:
                logging.warning(f'**获取系统库数据列表失败，数据库连接中断')
                return 'Unconnect'
    #定制功能2：获取T+帐套信息
    def GetActinfolist(self, sysdbname):
        logging.info(f'**获取{sysdbname}的帐套信息')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                con.autocommit(True)
                cur = con.cursor()
                # 核心点就在逻辑文件可能会出现和现有数据库重复的情况
                sql = f'''
                  use master
                  select  ('帐套号:' + convert(varchar,cacc_num) + '  帐套名:' + cacc_name) as wm,cacc_num,dsname from [{sysdbname}]..eap_account order by cacc_num     
                  '''
                try:
                    cur.execute(sql)
                    rt = cur.fetchall()
                    # rs = [rt[0][0], rt[1][0]]
                    con.autocommit(False)
                    cur.close()
                    logging.info(f'**获取{sysdbname}的帐套信息成功')
                    return rt
                except Exception as e:
                    logging.error(f'**获取{sysdbname}的帐套信息失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**获取{sysdbname}的帐套信息失败，数据库连接中断')
                return 'Unconnect'
        else:
            if con:
                con.autocommit = True
                cur = con.cursor()
                # 核心点就在逻辑文件可能会出现和现有数据库重复的情况
                sql = f'''
                  use master
                  select  ('帐套号:' + convert(varchar,cacc_num) + '  帐套名:' + cacc_name) as wm,cacc_num,dsname from [{sysdbname}]..eap_account  order by cacc_num        
                  '''
                try:
                    cur.execute(sql)
                    rows = None
                    # this section will only return the last result from the query
                    while cur.nextset():
                        try:
                            rows = cur.fetchall()
                        except Exception as e:
                            print("Skipping non rs message: {}".format(e))
                        continue
                    rs = rows
                    # rt = tuple2listodbc(rs)
                    # rl = [rt[0], rt[1]]
                    con.autocommit = False
                    cur.close()
                    logging.info(f'**获取{sysdbname}的帐套信息成功')
                    return rs
                except Exception as e:
                    logging.error(f'**获取{sysdbname}的帐套信息失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**获取{sysdbname}的帐套信息失败，数据库连接中断')
                return 'Unconnect'
    def GetDsName(self,sysdbname,acctnum):
        logging.info(f'**获取{sysdbname}的帐套信息')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                con.autocommit(True)
                cur = con.cursor()
                # 核心点就在逻辑文件可能会出现和现有数据库重复的情况
                sql = f'''
                          use master
                          select dsname from [{sysdbname}]..eap_account where cacc_num = {acctnum}   
                          '''
                try:
                    cur.execute(sql)
                    rt = cur.fetchall()
                    # rs = [rt[0][0], rt[1][0]]
                    rs = tuple2listodbc(rt)
                    con.autocommit(False)
                    cur.close()
                    logging.info(f'**获取{sysdbname}的帐套信息成功')
                    return rs
                except Exception as e:
                    logging.error(f'**获取{sysdbname}的帐套信息失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**获取{sysdbname}的帐套信息失败，数据库连接中断')
                return 'Unconnect'
        else:
            if con:
                con.autocommit = True
                cur = con.cursor()
                # 核心点就在逻辑文件可能会出现和现有数据库重复的情况
                sql = f'''
                          use master
                          select dsname from [{sysdbname}]..eap_account where cacc_num = {acctnum}   
                          '''
                try:
                    cur.execute(sql)
                    rows = None
                    # this section will only return the last result from the query
                    while cur.nextset():
                        try:
                            rows = cur.fetchall()
                        except Exception as e:
                            print("Skipping non rs message: {}".format(e))
                        continue
                    rs = rows
                    rt = tuple2listodbc(rs)
                    con.autocommit = False
                    cur.close()
                    logging.info(f'**获取{sysdbname}的帐套信息成功')
                    return rt
                except Exception as e:
                    logging.error(f'**获取{sysdbname}的帐套信息失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**获取{sysdbname}的帐套信息失败，数据库连接中断')
                return 'Unconnect'
    #定制功能3：获取用户信息
    def GetUsrlist(self,acctdbname,state):
        logging.info(f'**获取{acctdbname}的用户信息')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                con.autocommit(True)
                cur = con.cursor()
                # 核心点就在逻辑文件可能会出现和现有数据库重复的情况
                if state == 1:
                    sql = f'''
                      use master
                      select  ('姓名: ' + code + ' 账号: ' + name) as wm ,mobile from {acctdbname}..EAP_User where  IdMarketingOrgan=1 and PersonName !='系统用户' and isweb = 1 and isstoped = 0 and isadmin = {state}  order by code      
                      '''
                else:
                    sql = sql = f'''
                      use master
                      select  ('姓名: ' + code + ' 账号: ' + name) as wm ,mobile from {acctdbname}..EAP_User where  IdMarketingOrgan=1 and PersonName !='系统用户' and isweb = 1 and isstoped = 0  order by code      
                      '''
                try:
                    cur.execute(sql)
                    rt = cur.fetchall()
                    # rs = [rt[0][0], rt[1][0]]
                    con.autocommit(False)
                    cur.close()
                    logging.info(f'**{acctdbname}的用户信息成功')
                    return rt
                except Exception as e:
                    logging.error(f'**{acctdbname}的用户信息失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**{acctdbname}的用户信息失败，数据库连接中断')
                return 'Unconnect'
        else:
            if con:
                con.autocommit = True
                cur = con.cursor()
                # 核心点就在逻辑文件可能会出现和现有数据库重复的情况
                if state==1:
                    sql = f'''
                      use master
                      select  ('姓名: ' + code + ' 账号: ' + name) as wm ,mobile from {acctdbname}..EAP_User where  IdMarketingOrgan=1 and PersonName !='系统用户'  and isweb = 1 and isstoped = 0 and isadmin = {state}  order by code      
                      '''
                else:
                    sql =   sql = f'''
                      use master
                      select  ('姓名: ' + code + ' 账号: ' + name) as wm ,mobile from {acctdbname}..EAP_User where  IdMarketingOrgan=1 and PersonName !='系统用户' and isweb = 1 and isstoped = 0  order by code      
                      '''
                try:
                    cur.execute(sql)
                    rows = None
                    # this section will only return the last result from the query
                    while cur.nextset():
                        try:
                            rows = cur.fetchall()
                        except Exception as e:
                            print("Skipping non rs message: {}".format(e))
                        continue
                    rs = rows
                    # rt = tuple2listodbc(rs)
                    # rl = [rt[0], rt[1]]
                    con.autocommit = False
                    cur.close()
                    logging.info(f'**{acctdbname}的用户信息成功')
                    return rs
                except Exception as e:
                    logging.error(f'**帐套{acctdbname}的用户信息失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**{acctdbname}的用户信息失败，数据库连接中断')
                return 'Unconnect'
    # 定制功能4：修改账号密码为123456
    def ActUsrREpwd(self,sysdbname,acctdbname,usrname,acctnum):
        logging.info(f'**重置{sysdbname}的{acctdbname}的{usrname}的密码')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                try:
                    con.autocommit(True)
                    cur = con.cursor()
                    sql = f'''
                            use master
                            update {sysdbname}..Eap_User set Password = 'FOG2ALH9V59HQzuI6NhSkQ==' where cacc_num = '{acctnum}' and name = '{usrname}'
                            update {acctdbname}..Eap_User set Password = 'FOG2ALH9V59HQzuI6NhSkQ==' where name = '{usrname}'
                                   '''
                    cur.execute(sql)
                    # print(sql)
                    RC = cur.rowcount
                    while cur.nextset():
                        pass
                    cur.close()
                    if RC == 0:
                        logging.info(f'**重置{usrname}密码失败，0行受到影响')
                    else:
                        logging.info(f'**重置{usrname}密码成功')
                    return True
                except Exception as e:
                    # print(e)
                    logging.error(f'**重置{usrname}密码失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**重置{usrname}密码失败，数据库连接中断')
                return 'Unconnect'
        else:
            if con:
                try:
                    cur = con.cursor()
                    sql = f''' 
                            use master
                            update {sysdbname}..Eap_User set Password = 'FOG2ALH9V59HQzuI6NhSkQ==' where cacc_num = '{acctnum}' and name = '{usrname}'
                            update {acctdbname}..Eap_User set Password = 'FOG2ALH9V59HQzuI6NhSkQ==' where name = '{usrname}'
                            '''
                    # print(sql)
                    con.autocommit = True
                    cur.execute(sql)
                    RC = cur.rowcount
                    while cur.nextset():
                        pass
                    cur.close()
                    con.autocommit = False
                    if RC == 0:
                        logging.info(f'**重置{usrname}密码失败，0行受到影响')
                    else:
                        logging.info(f'**重置{usrname}密码成功')
                    return True
                except Exception as e:
                    con.autocommit = False
                    logging.error(f'**重置{usrname}密码失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**重置{usrname}密码失败，数据库连接中断')
                return 'Unconnect'
    # 定制功能5：修改admin账号密码为123456
    def AdminREpwd(self, sysdbname):
        logging.info(f'**重置{sysdbname}的admin的密码')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                try:
                    con.autocommit(True)
                    cur = con.cursor()
                    sql = f'''
                               use master
                               update {sysdbname}..Eap_configpath set AdminPassword = 'FOG2ALH9V59HQzuI6NhSkQ=='                
                                      '''
                    cur.execute(sql)
                    print(sql)
                    RC = cur.rowcount
                    while cur.nextset():
                        pass
                    cur.close()
                    if RC == 0:
                        logging.info(f'**重置{sysdbname}的admin的密码失败，0行受到影响')
                    else:
                        logging.info(f'**重置{sysdbname}的admin的密码成功')
                    return True
                except Exception as e:
                    # print(e)
                    logging.error(f'**重置{sysdbname}的admin的密码失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**重置{sysdbname}的admin的密码失败，数据库连接中断')
                return 'Unconnect'
        else:
            if con:
                try:
                    cur = con.cursor()
                    sql = f''' 
                               use master
                               update {sysdbname}..Eap_configpath set AdminPassword = 'FOG2ALH9V59HQzuI6NhSkQ=='  
                               '''
                    print(sql)
                    con.autocommit = True
                    cur.execute(sql)
                    RC = cur.rowcount
                    while cur.nextset():
                        pass
                    cur.close()
                    con.autocommit = False
                    if RC == 0:
                        logging.info(f'**重置{sysdbname}的admin的密码失败，0行受到影响')
                    else:
                        logging.info(f'**重置{sysdbname}的admin的密码成功')
                    return True
                except Exception as e:
                    con.autocommit = False
                    logging.error(f'**重置{sysdbname}的admin的密码失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**重置{sysdbname}的admin的密码失败，数据库连接中断')
                return 'Unconnect'
 # 定制功能6：修正Clouduserid
    def CloudIDRepair(self,sysdbname,acctdbname,usrname,acctnum,clouduid):
        logging.info(f'**修复{sysdbname}的{acctdbname}的{usrname}的clouduserid')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                try:
                    con.autocommit(True)
                    cur = con.cursor()
                    sql = f'''
                            use master
                            update {sysdbname}..Eap_User set clouduserid = '{clouduid}' where cacc_num = '{acctnum}' and name = '{usrname}'
                            update {acctdbname}..Eap_User set clouduserid = '{clouduid}' where name = '{usrname}'
                                   '''
                    cur.execute(sql)
                    # print(sql)
                    RC = cur.rowcount
                    while cur.nextset():
                        pass
                    cur.close()
                    if RC == 0:
                        logging.info(f'**修复{usrname}clouduserid失败，0行受到影响')
                    else:
                        logging.info(f'**修复{usrname}clouduserid成功')
                    return True
                except Exception as e:
                    # print(e)
                    logging.error(f'**修复{usrname}clouduserid失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**修复{usrname}clouduserid失败，数据库连接中断')
                return 'Unconnect'
        else:
            if con:
                try:
                    cur = con.cursor()
                    sql = f''' 
                            use master
                            update {sysdbname}..Eap_User set clouduserid = '{clouduid}' where cacc_num = '{acctnum}' and name = '{usrname}'
                            update {acctdbname}..Eap_User set clouduserid = '{clouduid}' where name = '{usrname}'
                            '''
                    # print(sql)
                    con.autocommit = True
                    cur.execute(sql)
                    RC = cur.rowcount
                    while cur.nextset():
                        pass
                    cur.close()
                    con.autocommit = False
                    if RC == 0:
                        logging.info(f'**修复{usrname}clouduserid失败，0行受到影响')
                    else:
                        logging.info(f'**修复{usrname}clouduserid成功')
                    return True
                except Exception as e:
                    con.autocommit = False
                    logging.error(f'**修复{usrname}clouduserid失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**修复{usrname}clouduserid失败，数据库连接中断')
                return 'Unconnect'
# 定制功能7：单个账套所有的空密码重置为123456
    def OneAcctPwdRe(self,sysdbname,acctdbname,acctnum):
        logging.info(f'**重置{sysdbname}的{acctdbname}的空密码为123456')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                try:
                    con.autocommit(True)
                    cur = con.cursor()
                    sql = f'''
                            use master
                            update {sysdbname}..Eap_User set password = 'FOG2ALH9V59HQzuI6NhSkQ==' where cacc_num = '{acctnum}' and password = 'dL4Wl5cQ1MTnxmR4VgiEVg==' 
                            update {acctdbname}..Eap_User set password = 'FOG2ALH9V59HQzuI6NhSkQ==' where  password = 'dL4Wl5cQ1MTnxmR4VgiEVg==' and IdMarketingOrgan=1 and PersonName !='系统用户'
                                   '''
                    cur.execute(sql)
                    # print(sql)
                    RC = cur.rowcount
                    while cur.nextset():
                        pass
                    cur.close()
                    if RC == 0:
                        logging.info(f'**重置{acctdbname}的空密码为123456，0行受到影响')
                    else:
                        logging.info(f'**重置{acctdbname}的空密码为123456成功')
                    return True
                except Exception as e:
                    # print(e)
                    logging.error(f'**重置{acctdbname}的空密码为123456失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**重置{acctdbname}的空密码为123456失败，数据库连接中断')
                return 'Unconnect'
        else:
            if con:
                try:
                    cur = con.cursor()
                    sql = f''' 
                            use master
                            update {sysdbname}..Eap_User set password = 'FOG2ALH9V59HQzuI6NhSkQ==' where cacc_num = '{acctnum}' and password = 'dL4Wl5cQ1MTnxmR4VgiEVg==' 
                            update {acctdbname}..Eap_User set password = 'FOG2ALH9V59HQzuI6NhSkQ==' where  password = 'dL4Wl5cQ1MTnxmR4VgiEVg==' and IdMarketingOrgan=1 and PersonName !='系统用户'           
                            '''
                    # print(sql)
                    con.autocommit = True
                    cur.execute(sql)
                    RC = cur.rowcount
                    while cur.nextset():
                        pass
                    cur.close()
                    con.autocommit = False
                    if RC == 0:
                        logging.info(f'**重置{acctdbname}的空密码为123456失败，0行受到影响')
                    else:
                        logging.info(f'**重置{acctdbname}的空密码为123456成功')
                    return True
                except Exception as e:
                    con.autocommit = False
                    logging.error(f'**重置{acctdbname}的空密码为123456失败，失败原因为{e}')
                    return False
            else:
                logging.warning(f'**重置{acctdbname}的空密码为123456失败，数据库连接中断')
                return 'Unconnect'
    def Get_bak_dblist(self, bakfile):
        logging.info(f'**获取数据库{bakfile}所有的表名字')
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                con.autocommit(True)
                cur = con.cursor()
                sql = f"RESTORE HEADERONLY FROM  DISK = '{bakfile}'"
                print('sql',sql)
                cur.execute(sql)
                rs = cur.fetchall()
                tb = tuple2list(rs)
                cur.close()
                logging.info(f'**获取{bakfile}所有的数据库名字成功')
                return tb
            else:
                logging.warning(f'**获取{bakfile}所有的数据库名字失败，数据库连接中断')
                return 'Unconnect'
        else:
            # 特别注意odbc不能随便用fetchall
            if con:
                cur = con.cursor()
                sql = f"RESTORE HEADERONLY FROM  DISK = '{bakfile}'"
                try:
                    cur.execute(sql)
                    rows = None
                    rows = cur.fetchall()
                    rs = rows
                    rl =[]
                    count = 1
                    for i in rs:
                        ro = [count,i[9]]
                        rl.append(ro)
                        count+=1
                    rt = rl
                    con.autocommit = False
                    cur.close()
                    logging.info(f'**获取{bakfile}所有的数据库名字成功')
                    return rt
                except Exception as e:
                    logging.error(f'**获取{bakfile}所有的数据库名字失败，数据库连接中断')
                    return False
            else:
                logging.warning(f'**获取{bakfile}所有的数据库名字失败，数据库连接中断')
                return 'Unconnect'
    def Restore_DAO_DB(self,sql):
        con = self._conn
        if self._dver == 'pymssql driver':
            if con:
                # 构建新的sql，通过修改文件位置保证物理文件不重复
                try:
                    cur = con.cursor()
                    con.autocommit(True)
                    cur.execute(sql)
                    con.autocommit(False)
                    cur.close()
                    logging.info(f'**执行{sql}成功')
                    return True
                except Exception as e:
                        con.autocommit(False)
                        cur.close()
                        res = str(e)
                        logging.error(f'**执行{sql}失败，失败原因为{e}')
                        raise Exception('恢复失败')
            else:
                # logging.warning(f'**还原数据库{dbname}，途中数据库连接中断')
                return 'Unconnect'
        else:
            if con:
                try:
                    # 执行备份
                    cur = con.cursor()
                    con.autocommit = True
                    print('sql',sql)
                    cur.execute(sql)
                    # 这一步很重要是还原语句执行后等待有返回结果操作，如果没有这一步，还原的数据库会一直显示状态为正在还原\
                    # (题外话：当时就是没有写这一步导致浪费了我一上午时间在测试这个一直显示数据库状态为正在还原中)
                    while cur.nextset():
                        pass
                    print("还原执行完成")
                    con.commit()  # 记住 commit
                    time.sleep(5)
                    cur.close()
                    # logging.info(f'**还原数据库{dbname}成功')
                    con.autocommit = False
                    return True
                except Exception as e:
                    con.autocommit = False
                    cur.close()
                    res = str(e)
                    print(e)
                    # logging.error(f'**还原数据库{dbname}失败，失败原因为{e}')
                    return False
            else:
                # logging.warning(f'**还原数据库{dbname}，途中数据库连接中断')
                return 'Unconnect'
if __name__ == '__main__':
    # driver = '{SQL Server}'
    # driver ='pymssql driver'
    # host = '127.0.0.1'
    # uname = 'sa'
    # upwd = '123'
    # basedb = 'master'
    # dbname = 'testc'
    # path ='G:\\123.bak'
    # filename = 'E:\\testc.bak'
    # # oldlogiclist= ['Ufmodel','Ufmodel_LOG']
    # dbpath = 'E:'
    # dbname ='testc.bak'
    # oldlogfilelist = ['E:\\testc\\testc.mdf','E:\\testc\\testc.ldf']
    # newlogiclist = ['E:\\testc\\testc.mdf','E:\\testc\\testc.ldf']
    # a = TsDBdriver(driver,host,uname,upwd,basedb)
    # b = a.RepeatDB(dbname)
    # # rs = a.GetLogicallist(dbname)
    # # rs = a.RestoreDB(filename, dbname, oldlogiclist, newlogiclist)
    # # rs = a.DeleteDB(dbname)
    # # rs = a.detachDB(dbname)
    # # rs = a.AttachDB(dbname,oldlogfilelist)
    # # rs = a.DBlist(dbname)
    # # rs = a.GetbakLogic(dbname, dbpath)
    # rs = a.DBCC('brk1')
    # print(rs)
    host= '127.0.0.1'
    uname= 'sa'
    upwd = '123'
    driver='{SQL Server}'
    basedb = 'master'
    conn = TsDBdriver(driver, host, uname, upwd, basedb)
    bakfile = r'D:\自动化处理导账\U8\HKJ-557071\ufdata.bak'
    print(conn.Get_bak_dblist(bakfile))