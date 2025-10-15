import configparser
import os
import time
import datetime, logging
from win32gui import *
import zipfile
import gzip
from FileFunctions import mkdir, ExistFile,getFilename
import ast
import pyodbc
import shutil
import psutil

'''
导账专用
'''
# 解压到当前文件夹
def ZipThisFile(zipfile):
    zip_src = zipfile
    file_name = zipfile.split('\\')[-1]
    print('file_name',file_name)
    dst_src = zipfile.split(file_name)[0] + str(file_name).replace('.zip','.bak')
    print('dst_src',dst_src)
    try:
        gzip_unzip_file(zip_src,dst_src)
        return dst_src
    except Exception as e:
        print('解压错误:')
        print(e)
        return False
# 读进度用的功能
def ReadProcess():
    path = os.getcwd()
    path = repath(path)
    filename = 'process.txt'
    file = path + '\\temp\\' + filename
    with open(file, "r", encoding='UTF-8') as f:
        data = f.readline()
        return data
# 写进度用的功能
def WriteProcess(info):
    path = os.getcwd()
    path = repath(path)
    filename = 'process.txt'
    file = path + '\\temp\\' + filename
    info = str(info)
    try:
        with open(file, "w", encoding='UTF-8') as f:
            f.write(info)
            return True
    except Exception as e:
        return str(e)
def Booltobit(value):
    if value == True or value == 1:
        return 1
    elif value == False or value == 0:
        return 0
    else:
        return value
def kill_prosse(name):
    process_list = psutil.process_iter()
    # 遍历进程列表，查找指定进程名的进程并关闭
    for proc in process_list:
        try:
            pinfo = proc.as_dict(attrs=['pid', 'name'])
            if pinfo['name'] == name:
                os.system(f"taskkill /F /PID {pinfo['pid']}")
                # os.kill(pinfo['pid'],signal.SIGTERM)
                break
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
def Strangkill(name):
    try:
        os.system(f"taskkill /F /IM {name}")
    except:
        pass
def taskidtoTime(taskid):
    try:
        timeint = int(taskid)
        timestamp = time.localtime(timeint)
        stadardTime = time.strftime("%Y-%m-%d %H:%M:%S", timestamp)
        return str(stadardTime)
    except:
        return taskid
def reportRebuild(reportinfos):
    try:
        reportRebuildinfos=[]
        for report in reportinfos:
            report[0] = taskidtoTime(report[0])
            reportRebuildinfos.append(report)
        return reportRebuildinfos
    except:
        return reportinfos
'''
基本功能1：类型、格式转换
'''


# 类型转换1：str转换到List
def strToList(str_list):
    try:
        newlist = ast.literal_eval(str_list)
        return newlist
    except:
        return False


# 类型转换2：把tuple转换到list
def tuple2list(Lst):
    newLst = []
    if isinstance(Lst,list):
        for a in Lst:
            if isinstance(a, tuple):
                newLst.append(a[0])
        return newLst
    else:
        return []
def tuple2listodbc(Lst):
    newLst = []
    if isinstance(Lst, list):
        for a in Lst:
            if isinstance(tuple(a), tuple):
                newLst.append(a[0])
        return newLst
    else:
        return []
def tuple2listsqlite(Lst):
    newLst = []
    if isinstance(Lst, list):
        for a in Lst:
            if isinstance(tuple(a), tuple):
                newLst.append(list(a))
        return newLst
    else:
        return []
# 格式转换1：把相对路径转绝对路径用的，因为数据库的脚本里需要的是绝对路径
def repath(path):
    newpath = path.replace('/', '\\')
    return newpath
# 去除多余的\
def Moveshader(txt):
    newtxt = txt.replace('\\\\','\\')
    return newtxt
'''
基本功能2：数据清洗-去重、去制表符号
'''


# 数值转换：去除空格、回车等制表符号
def Realdata(data):
    if str(data).replace("\n", "").replace("\t", "").replace(" ", "") == '' or data is None:
        data = ''
        return data
    else:
        return data


# list去除多余的数据（如果为空不去除）
def ListRemove(list, data):
    if data is None or str(data).replace("\n", "").replace("\t", "").replace(" ", "") == '':
        return list
    elif data in list:
        list.remove(data)
        return list
    else:
        return list


'''
基本功能3：判断功能
'''


# 判断框里是否有数据的
def Existdata(data):
    if str(data).replace("\n", "").replace("\t", "").replace(" ", "") == '' or data is None:
        return False
    else:
        return True


'''
基本功能4：读写配置文件、读写文档
'''


# 获取日志的用的
def getlogs(file, type):
    files = os.listdir(file)
    logs = []
    for a in files:
        if a.endswith(f'.{type}'):
            logs.append(a)
    return logs


# 用来判断日志里，哪个是最新的日志（比较time用的，这里用的max方法，可能在2021-6-7和2021-06-07比较的时候会出问题）
def getNewlogs(file, type):
    logs = getlogs(file, type)
    times = []
    for log in logs:
        name = log.replace('.log', '')
        try:
            timedata = time.strptime(name, "%Y-%m-%d")
            times.append(name)
        except:
            pass
    if len(times) > 0:
        return max(times)
    else:
        return False


# 检测config里一些【是与否】模式用的
def checkMode(data):
    if data == '0' or data == '1':
        return True
    else:
        return False


# 获取日志对应字段用的
def getConfig(CigType, CigKey):
    path = os.getcwd()
    path = repath(path)
    filename = 'config.ini'
    file = path + '\\config\\' + filename
    cf = configparser.ConfigParser()
    cf.read(file)
    value = cf.get(f"{CigType}", f"{CigKey}")
    return (value)


# 保存config文件用的
def saveConf(type, basekey, newvalue):
    path = os.getcwd()
    path = repath(path)
    filename = 'config.ini'
    file = path + '\\config\\' + filename
    cf = configparser.ConfigParser()
    cf.read(file)  #
    try:
        cf.set(type, basekey, newvalue)
        cf.write(open(file, 'w'))  # 这个写入很关键
        return True
    except Exception as e:
        return e


# 读进度用的功能
def ReadProcess():
    path = os.getcwd()
    path = repath(path)
    filename = 'process.txt'
    file = path +'\\' +filename
    with open(file, "r", encoding='UTF-8') as f:
        data = f.readline()
        return data
# 类型转换1：str转换到List
def strToList(str_list):
    try:
        newlist = ast.literal_eval(str_list)
        return newlist
    except:
        return False

# 写进度用的功能
def WriteProcess(info):
    path = os.getcwd()
    path = repath(path)
    filename = 'process.txt'
    file = path +'\\'+ filename
    info = str(info)
    try:
        with open(file, "w", encoding='UTF-8') as f:
            f.write(info)
            return True
    except Exception as e:
        return str(e)
# 写lst用
def WriteLst(Lst,bakpath):
    filename = 'UF2KAct.Lst'
    file = bakpath + filename
    Lst = str(Lst)
    try:
        with open(file, "w", encoding='UTF-8') as f:
            f.write(Lst)
            return True
    except Exception as e:
        return str(e)

'''
特殊功能1：处理zip包功能
'''
# 解压（后面夹的utf_8和cp437是为了避免解压乱码，实际是用rename的方式，去改那个解压出来的乱码名字）
def unzip_file(zip_src, dst_dir):
    r = zipfile.is_zipfile(zip_src)
    if r:
        print('解压：',zip_src)
        fz = zipfile.ZipFile(zip_src, 'r')
        print('解压成功')
        for file in fz.namelist():
            try:
                newfile = file.encode('cp437').decode('gbk')
                fz.extract(file, dst_dir)
                oldfilename = dst_dir + '\\' + file
                newfilename = dst_dir + '\\' + newfile
                try:
                    os.rename(oldfilename, newfilename)
                except:
                    raise Exception('Rename failed')
            except:
                newfile = file.encode('utf-8').decode('utf-8')
                fz.extract(file, dst_dir)
    else:
        raise Exception(f'{zip_src} is not zipfile')


# 压缩
def zip_file(src_dir):
    zip_name = src_dir + '.zip'
    z = zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED)
    for dirpath, dirnames, filenames in os.walk(src_dir):
        fpath = dirpath.replace(src_dir, '')
        fpath = fpath and fpath + os.sep or ''
        for filename in filenames:
            z.write(os.path.join(dirpath, filename), fpath + filename)
    z.close()
def gzip_file(src_file,zip_file):
    filesrc = getFilename(src_file)
    f = open(f"{src_file}", "rb")
    value = f.read()
    f.close()
    gz_file = gzip.GzipFile(filename=f"{filesrc}", mode="wb",compresslevel = 9, fileobj = open(f"{zip_file}", "wb"))
    gz_file.write(value)
    gz_file.close()

def gzip_unzip_file(zipfile,dst_file):
    with gzip.open(f'{zipfile}', 'rb') as f_in:
        with open(f'{dst_file}', 'wb') as f_out:
            shutil.copyfileobj(f_in, f_out)

def file2zip(zip_file_name:str, file_names:list):
    """ 将多个文件夹中文件压缩存储为zip

    :param zip_file_name:   /root/Document/test.zip
    :param file_names:      ['/root/user/doc/test.txt', ...]
    :return:
    """
    # 读取写入方式 ZipFile requires mode 'r', 'w', 'x', or 'a'
    # 压缩方式  ZIP_STORED： 存储； ZIP_DEFLATED： 压缩存储
    with zipfile.ZipFile(zip_file_name, mode='w', compression=zipfile.ZIP_DEFLATED) as zf:
        for fn in file_names:
            parent_path, name = os.path.split(fn)

            # zipfile 内置提供的将文件压缩存储在.zip文件中， arcname即zip文件中存入文件的名称
            # 给予的归档名为 arcname (默认情况下将与 filename 一致，但是不带驱动器盘符并会移除开头的路径分隔符)
            zf.write(fn, arcname=name)
            # 等价于以下两行代码
            # 切换目录， 直接将文件写入。不切换目录，则会在压缩文件中创建文件的整个路径
            # os.chdir(parent_path)
            # zf.write(name)


# 用来返回压缩包里实际的压缩文件名，避免zip包被改过名字的烦恼
def getzipfilename(zip_src):
    r = zipfile.is_zipfile(zip_src)
    if r:
        filelist = []
        fz = zipfile.ZipFile(zip_src, 'r')
        for file in fz.namelist():
            try:
                newfile = file.encode('cp437').decode('gbk')
            except:
                newfile = file.encode('utf-8').decode('utf-8')
            filelist.append(newfile)
        return filelist
    else:
        raise Exception(f'{zip_src} is not zipfile')


'''
特殊功能2：工具重开检测
'''


# 防止重开
def checkRestart(winTitle):
    titles = set()

    def foo(hwnd, nouse):
        # 去掉下面这句就所有都输出了，但是我不需要那么多
        if IsWindow(hwnd) and IsWindowEnabled(hwnd) and IsWindowVisible(hwnd):
            titles.add(GetWindowText(hwnd))

    EnumWindows(foo, 0)
    lt = [t for t in titles if t]
    lt.sort()
    if winTitle in lt:
        return False
    else:
        return True


'''
特殊功能3：初始化日志、文件夹
'''


# 初始化文件夹
def initializationfile():
    logging.info('文件系统初始化开始')
    # 首先初始化一级文件夹
    logfile = mkdir('./logs')
    configfile = mkdir('./config')
    helpfile = mkdir('./help')
    datafile = mkdir('./Data')
    tempfile = mkdir('./temp')
    # 二级目录
    brkfile = mkdir('./Data/broken')
    orifile = mkdir('./Data/orifile')
    bakfile = mkdir('./Data/bakfile')
    reprfile = mkdir('./Data/repaired')
    OKfile = mkdir('./Data/OKzip')
    testfile = mkdir('./temp/testdb')
    # 三级目录
    brklogic = mkdir('./Data/broken/logicfile')
    orilogic = mkdir('./Data/orifile/logicfile')
    baklogic = mkdir('./Data/bakfile/logicfile')
    brkzip = mkdir('./Data/broken/zipfile')
    orizip = mkdir('./Data/orifile/zipfile')
    bakzip = mkdir('./Data/bakfile/zipfile')
    logging.info('文件系统初始化完成')


# 初始化文档
def initializationdocument():
    logging.info('关键文档初始化开始')
    logging.info('配置文件初始化开始')
    # 配置生成
    path = './config'
    filename = 'config'
    type = 'ini'
    configset = ExistFile(path, filename, type)
    if not configset:
        logging.warning('检测到没有config文件，开始重新生成配置文件')
        with open(".\\config\\config.ini", "w") as f:
            f.write(r'''
[SQL-config]
host = 127.0.0.1
port = 1433
user = sa
password = 123
brokename = broken
originame = origin
sparename = origin1

[File-config]
brokesavepath = .\Data\broken\zipfile
originsavepath = .\Data\orifile\zipfile
repairsavepath = .\Data\repaired
sparesavepath = .\Data\bakfile\zipfile
brokelogicpath = .\Data\broken\logicfile
originlogicpath = .\Data\orifile\logicfile
sparelogicpath = .\Data\bakfile\logicfile

[Other-config]
repairmode = 0
dataclearmode = 1
outmode = 1
bakmode = 1
manualmode = 1

[Version-config]
version = V 3.00
            ''')
        logging.info('config生成成功')
    else:
        logging.info('检测到config文件，开始重置版本号')
        ver = saveConf('Version-config', 'version', 'V 3.00')
    logging.info('配置文件说明初始化开始')
    # config说明文件
    path = './config'
    filename = '配置说明'
    type = 'txt'
    statementset = ExistFile(path, filename, type)
    if not statementset:
        logging.warning('没有配置说明，开始自动生成')
        with open(".\\config\\配置说明.txt", "w") as f:
            f.write(r'''
        　[SQL-config]
host = 123456
user = sa
password = 123
brokename = broken
originame = origin
sparename = origin1

；host 是服务器地址，user是用户名，密码是数据库密码，brokename是损坏数据库恢复的名字
originame是空账恢复到数据库里的名字 sparename是备用账套恢复到数据库的名字
[File-config]
brokesavepath = .\Data\broken\zipfile
originsavepath = .\Data\orifile\zipfile
repairsavepath = .\Data\repaired
sparesavepath = .\Data\bakfile\zipfile
brokelogicpath = .\Data\broken\logicfile
originlogicpath = .\Data\orifile\logicfile
sparelogicpath = .\Data\bakfile\logicfile

；数据恢复路径

[Other-config]
repairmode = 0
；以前的模式，已经废除
dataclearmode = 1
；是否清理数据 0表示否
outmode = 1
；备用功能
bakmode = 1
；是否自动补全备用账套 0表示否
manualmode = 1
；是否手工补充修复表 0表示否

[Version-config]
version = V 3.00
版本号

                    ''')
        logging.info('配置说明生成成功！')
    logging.info('进程文件初始化开始')
    #  sparefile文件生成
    path = './temp'
    filename = 'process'
    type = 'txt'
    sparfileset = ExistFile(path, filename, type)
    if not sparfileset:
        logging.warning('进程文件不存在，开始重新生成')
        with open(".\\temp\\process.txt", "w") as f:
            f.write('[0,'']')
        logging.info('进程文件生成成功')
    else:
        logging.info('检测到processs文件，开始重置进程')
        WriteProcess([0, ''])
    logging.info('文档初始化结束')


# 开启日志用的，（但实际不调用这个函数一样开启了，不明所以）
def logstart():
    logging.info('日志系统初始化开始！')
    logname = datetime.datetime.now().strftime('%Y-%m-%d')
    LOG_FORMAT = "%(asctime)s - %(levelname)s - %(message)s"
    DATE_FORMAT = "%m/%d/%Y %H:%M:%S %p"
    createfile = mkdir('.\logs')  # 生成日志
    logging.basicConfig(filename=f'.\logs\{logname}.log', level=logging.DEBUG, format=LOG_FORMAT, datefmt=DATE_FORMAT)
    logging.info('日志系统初始化结束！')


'''
额外写的，获取数据库驱动列表的
'''
def GetOdbcdriver():
    driver_names = ['{'+ x +'}' for x in pyodbc.drivers() if x.endswith('SQL Server')]
    if driver_names:
        return driver_names
    else:
        print('(No suitable driver found. Cannot connect.)')
        return []
# 定义Odbc实例
def DriverList():
    baselist = ['pymssql driver']
    odbclist =GetOdbcdriver()
    try:
        driverlist = baselist + odbclist
        return driverlist
    except:
        return baselist

