from AutoDao import DaoAutoModel
from AutoDBrestore import DBRestorer
import os,time
from Configagent import mainConfig
from Jsonagent import Getjsondata,GetJsonAlldata
from basicFunc import kill_prosse
from AutoChange import ChangeAutoModel
from FileFunctions import Existfiles,ExistFloader,mkdir,initTempDir,transformChangeZip,transformAudfile,ClearWrongAud
from initData import initConfig,initModeJson,initImgJson
from TsDBdriver import TsDBdriver
from FileMode import IssueFileModel
from ReportDbfunc import BaseDBfunc
from basicFunc import Booltobit,WriteProcess
import logging


def InitAuto_Ai():
    logging.info('开始初始化信息')
    # 初始化文件
    # 寻找最初的路径
    base_dir = os.getcwd()
    # 没有找到config文件，就自动生成
    configpath = base_dir + r'\config.ini'
    basemodejsonpath = base_dir+ r'\modekey.json'
    baseimgjsonpath = base_dir+ r'\imgpath.json'
    baseoutputpat = base_dir+ r'\output'
    basedatapath = base_dir+ r'\data'
    basetemppath = base_dir+ r'\temp'
    logbasedir =  base_dir+ r'\logs'
    helpbasedir = base_dir + r'\help'
    reportbasename = base_dir +r'\report.db'
    progressbase = base_dir +r'\progress.txt'
    if not Existfiles(configpath):
        with open(configpath, "w",encoding='gbk') as f:
            f.write(initConfig)
    #有的话，就去找配置里几个路径
    # #先找json文件
    configinfo = mainConfig(configpath)
    # 读取json文件位置
    modejson, imgjson = configinfo.Getconfig('JsonConfig', 'modekeypath'), configinfo.Getconfig('JsonConfig', 'imgpath')
    if not Existfiles(modejson):
        with open(basemodejsonpath, "w") as f:
            f.write(initModeJson)
        configinfo.Updateconfig('JsonConfig','modekeypath',basemodejsonpath)
    if not Existfiles(imgjson):
        with open(baseimgjsonpath, "w") as f:
            f.write(initImgJson)
        configinfo.Updateconfig('JsonConfig', 'imgpath', baseimgjsonpath)
    #读取几个路径是不是存在
    outputpath, datapath, temppath = configinfo.Getconfig('FileConfig', 'outputpath'), configinfo.Getconfig('FileConfig', 'datapath'), configinfo.Getconfig('FileConfig', 'temppath')
    if not ExistFloader(outputpath):
        outputp = mkdir(baseoutputpat)
    if not ExistFloader(datapath):
        datap = mkdir(basedatapath)
    if not ExistFloader(temppath):
        tempp = mkdir(basetemppath)
    #日志系统初始化
    logdir = mkdir(logbasedir)
    #创建帮助文档
    helpdir = mkdir(helpbasedir)
    #创建报告数据库
    if not Existfiles(reportbasename):
        try:
            basedb = BaseDBfunc(reportbasename)
            basedb.CreateTaskTB()
            basedb.CreateIssueTB()
            basedb.CreateActionTB()
            basedb.InsertActionTB()
            basedb.CreateAccountTB()
            basedb.CreateResultTB()
            del basedb
        except Exception as e:
            pass
    print('progressbase',progressbase)
    if not Existfiles(progressbase):
        try:
            initprogress = WriteProcess(str(['-正在初始化-','-开始载入数据-','-loading-','启动中']))
        except:
            pass
    logging.info('初始化结束')
def Check_Config():
    logging.info('开始读取config')
    # 构造配置文件位置
    this_dir = os.getcwd()
    configpath = this_dir +r'\config.ini'
    # 读取所有配置
    configinfo = mainConfig(configpath)
    # 读取数据库配置
    driver,host,user,pwd =configinfo.Getconfig('DBConfig','driver'), configinfo.Getconfig('DBConfig','host'),configinfo.Getconfig('DBConfig','user'),configinfo.Getconfig('DBConfig','password')
    #读取倒爷登录信息
    duser,dpwd = configinfo.Getconfig('DaoYeConfig','loginuser'),configinfo.Getconfig('DaoYeConfig','loginpwd')
    #读取模式信息
    modelist = configinfo.GetValuelist('ModeConfig')
    #读取json文件位置
    modejson,imgjson = configinfo.Getconfig('JsonConfig','modekeypath'),configinfo.Getconfig('JsonConfig','imgpath')
    #文件读写路径
    outputpath,datapath,temppath,changepath,outbakpath = configinfo.Getconfig('FileConfig','outputpath'),configinfo.Getconfig('FileConfig','datapath'),configinfo.Getconfig('FileConfig','temppath'),configinfo.Getconfig('FileConfig','changepath'),configinfo.Getconfig('FileConfig','outbakpath')
    daoconfigpath = configinfo.Getconfig('FileConfig','daooutpath')
    daooutputfile = ''
    if Existfiles(daoconfigpath):
        try:
            daooutputfile = mainConfig(daoconfigpath).Getconfig('ver','path','')
        except KeyError:
            daooutputfile = ''
            logging.warning(f"未在 {daoconfigpath} 的 [ver] 节找到 path 配置，将使用空路径。")
    else:
        logging.warning(f"未找到导爷配置文件 {daoconfigpath}，相关转换目录将置为空。")
    configdict ={
    "dbconfig":[driver,host,user,pwd],
    "daoconfig":[duser,dpwd],
    "modeconfig":modelist,
    "jsonconfig":[modejson,imgjson],
    "fileconfig":[outputpath,datapath,temppath,daooutputfile,changepath,outbakpath]
    }
    del configinfo
    logging.info('读取配置完毕')
    return configdict

def Chase_Change_Data(configdict):
    logging.info('开始采集转换')
    #先恢复数据到数据库
    # 1-1根据模式读取行为逻辑
    modelist = configdict["modeconfig"]
    driver =  configdict["dbconfig"][0]
    host = configdict["dbconfig"][1]
    user = configdict["dbconfig"][2]
    pwd = configdict["dbconfig"][3]
    duser =  configdict["daoconfig"][0]
    dpwd =  configdict["daoconfig"][1]
    outputpath = configdict["fileconfig"][0]
    sourcepath =  configdict["fileconfig"][1]
    restorepath = configdict["fileconfig"][2]
    changeoutdao = configdict["fileconfig"][3]
    changepath = configdict["fileconfig"][4]
    outbakpath = configdict["fileconfig"][5]
    keydictpath = configdict["jsonconfig"][0]
    picpath0 = configdict["jsonconfig"][1]
    clear_output = initTempDir(outputpath)
    #拿到报表用的taskid
    taskid = str(int(time.time()))
    # 导账文件输出文件路径
    chasename = '导爷数据采集.exe'
    changename ='P_DataConvert.exe'
    print('picpath0', picpath0)
    print('sourcepath',sourcepath)
    # 记录ID
    this_dir = os.getcwd()
    report_dir = this_dir + r'\report.db'
    reportertask = BaseDBfunc(report_dir).InsertTask(taskid)
    WriteProcess(str(['-正在初始化-', '-开始载入数据-', '-loading-', '启动中']))
    # 根据模式去跑恢复
    logging.info('开始循环跑模式')
    for mode in modelist:
        print(f'切换{mode}模式')
        logging.info(f'开始{mode}模式')
        # 清空数据库
        dbiniter = TsDBdriver(driver, host, user, pwd,basedb='master')
        logging.info(f'链接结果：{dbiniter.SQLcon()}')
        dbiniter.initDeleteDB()
        logging.info(f'删除多余的库：{ dbiniter.initDeleteDB()}')
        # 清空临时文件
        clear_temp = initTempDir(restorepath)
        logging.info(f'清空临时目录：{clear_temp}')
        # picpath 代表 各个模式的采集图片，picpathc 代表转换工具的采集图片
        picpath = Getjsondata(mode,picpath0)
        print('picpath',picpath)
        picpathc = Getjsondata('Change',picpath0)
        print('picpathc',picpathc)
        keydict = GetJsonAlldata(keydictpath)
        print('keydict',keydict)
        oneorALL = keydict[mode]["isAll"]
        print('oneorALl',oneorALL)
        print('mode',mode)
        # 获取备份信息
        Issuemo = IssueFileModel(mode,sourcepath, keydict,taskid)
        Bakor = Issuemo.CreateRestorelist()
        logging.info(f'获取能用来恢复的备份信息:{Bakor}')
        # print('Bakor,开始恢复数据',Bakor)
        # 开始按模式恢复和采集
        # '''
        # 这个方法先不处理，用不到
        # '''
        logging.info('判断是批量采集还是单个循环')
        if oneorALL =='True':
            print('判断一次全部恢复')
            for bak in Bakor:
                print('bak',bak)
                WriteProcess(str([issueno, account, '恢复数据','进行中']))
                restore = DBRestorer(mode,driver,host,user,pwd,bak,restorepath,keydict,taskid)
                Dbrestor = restore(mode,driver,host,user,pwd,bak,restorepath,keydict,taskid).Mode_Chose()
                del restore
                WriteProcess(str([issueno,account,'恢复数据结束','进行中']))
                # print('Dbrestor',Dbrestor)
            # 先杀死进程，防止多开
            kill_chase = kill_prosse(chasename)
            WriteProcess(str([issueno, account, '采集数据', '进行中']))
            daoauto = DaoAutoModel(duser,dpwd,user,pwd,host,outputpath,picpath,mode,taskid)
            Chaser = daoauto.Chose_mode()
            WriteProcess(str([issueno, account, '采集数据结束', '进行中']))
            reporterchaser = BaseDBfunc(report_dir).InsertResult(taskid, issueno, account, '02', Booltobit(Chaser[0]), Chaser[1])
            print(Chaser)
            # 先杀死进程，防止多开
            kill_chase = kill_prosse(chasename)
            # 先杀死进程，防止多开
            kill_change = kill_prosse(changename)
            # 转换前先清除下没用的AUD
            ClearWrongAud(outputpath)
            WriteProcess(str([issueno, account, '转换数据', '进行中']))
            changeauto = ChangeAutoModel(duser,dpwd,user,pwd,host,outputpath,picpathc,taskid)
            Changner = changeauto.Changing()
            WriteProcess(str([issueno, account, '转换数据结束', '进行中']))
            change_mark = 'OK' if Changner else 'Error8'
            BaseDBfunc(report_dir).InsertResult(taskid, issueno, account, '03', Booltobit(Changner), change_mark)
            # 先杀死进程，防止多开
            kill_change = kill_prosse(changename)
            if not Changner:
                logging.warning(f'{issueno}的{account}的数据转换失败')
                WriteProcess(str([issueno, account, '转换数据失败', '进行中']))
            # 清空数据库，清空临时文件夹
            # 清空数据库
            dbiniter = TsDBdriver(driver, host, user, pwd, basedb='master')
            dbclear = dbiniter.initDeleteDB()
            # 清空临时文件
            clear_temp = initTempDir(restorepath)
            print('OK')
        elif oneorALL =='False':
            logging.info('单个循环采集-转换模式')
            print('判断一次次恢复')
            print('哈哈',Bakor)
            if Bakor != [] and len(Bakor)>0:
                for bak in Bakor:
                    issueno = bak[1]
                    account = bak[2]
                    logging.info(f'开始{issueno}的{account}的采集-转换')
                    print('bak',bak)
                    WriteProcess(str([issueno, account, '恢复数据', '进行中']))
                    logging.info(f'开始{issueno}的{account}的数据恢复')
                    restore = DBRestorer(mode, driver, host, user, pwd, bak, restorepath, keydict,taskid)
                    Dbrestor = restore.Mode_Chose()
                    logging.info(f'开始{issueno}的{account}的数据恢复结束')
                    WriteProcess(str([issueno, account, '恢复数据结束','进行中']))
                    print('Dbrestor',Dbrestor)
                    if Dbrestor != False:
                        logging.info(f'{issueno}的{account}的数据恢复成功')
                        del restore
                        clear_output =  initTempDir(outputpath)
                        kill_chase = kill_prosse(chasename)
                        WriteProcess(str([issueno, account, '采集数据', '进行中']))
                        logging.info(f'开始{issueno}的{account}的数据采集')
                        daoauto = DaoAutoModel(duser, dpwd, user, pwd, host, outputpath, picpath, mode,taskid)
                        Chaser = daoauto.Chose_mode()
                        WriteProcess(str([issueno, account, '采集数据结束','进行中']))
                        logging.info(f'{issueno}的{account}的数据采集结束')
                        reporterchaser = BaseDBfunc(report_dir).InsertResult(taskid,issueno,account,'02',Booltobit(Chaser[0]),Chaser[1])
                        kill_chase = kill_prosse(chasename)
                        print('Chaser[0]',Chaser[0])
                        if Chaser[0] == True:
                            logging.info(f'{issueno}的{account}的数据采集成功')
                            print(Chaser)
                            del daoauto
                            kill_change = kill_prosse(changename)
                            # 转换前先清除下没用的AUD
                            ClearWrongAud(outputpath)
                            WriteProcess(str([issueno, account, '转换数据', '进行中']))
                            logging.info(f'开始{issueno}的{account}的数据转换')
                            changeauto = ChangeAutoModel(duser, dpwd, user, pwd, host, outputpath, picpathc,taskid)
                            Changner = changeauto.Changing()
                            WriteProcess(str([issueno, account, '转换数据结束','进行中']))
                            kill_change = kill_prosse(changename)
                            change_mark = 'OK' if Changner else 'Error8'
                            BaseDBfunc(report_dir).InsertResult(taskid, issueno, account, '03', Booltobit(Changner), change_mark)
                            del changeauto
                            print('OK')
                            # 清空数据库
                            dbiniter = TsDBdriver(driver, host, user, pwd, basedb='master')
                            dbclear = dbiniter.initDeleteDB()
                            # 清空临时文件
                            clear_temp = initTempDir(restorepath)
                            #把所有的aud文件都拷贝到对应的路径下面。
                            if Changner==True:
                                WriteProcess(str([issueno, account, '转换数据成功', '进行中']))
                                logging.info(f'{issueno}的{account}的数据转换成功')
                                daozipfile = changeoutdao
                                if account =='':
                                    finallyfile = changepath +'\\'+issueno
                                    finallybakfile = outbakpath +'\\'+issueno
                                else:
                                    finallyfile = changepath + '\\' + issueno +'\\' +account
                                    finallybakfile = outbakpath + '\\' + issueno+'\\' +account
                                # 移动zip包
                                trans = transformChangeZip(daozipfile,finallyfile)
                                # 移动采集的目录
                                audbak = transformAudfile(outputpath, finallybakfile)
                                logging.info(f'开始{issueno}的{account}的数据整理')
                            else:
                                WriteProcess(str([issueno, account, '转换数据失败', '进行中']))
                                logging.warning(f'{issueno}的{account}的数据转换失败')
                                pass
                        else:
                            logging.warning(f'{issueno}的{account}的数据采集失败')
                            pass
                    else:
                        logging.warning(f'{issueno}的{account}的数据恢复失败')
                        pass
                if issueno and account:
                    logging.info(f'读取到{issueno}的{account}的信息，采集转换完毕')
                    WriteProcess(str([issueno,account, '全部流程完毕', '进行中']))
                else:
                    logging.warning(f'没有读取到问题号账套号信息')
                    WriteProcess(str(['issueno', 'account', '全部流程完毕', '进行中']))
            else:
                print(f'没有读取到bak路径')
                logging.warning(f'没有读取到bak路径')
                WriteProcess(str(['', '', '', '进行中']))
                pass
        else:
            logging.warning(f'其他位置模式')
            pass
    WriteProcess(str(['', '', '转换数据结束', '完成']))
    time.sleep(3)
    logging.info('所有步骤完成')
    return True
def MihayoStart():
    try:
        a = Check_Config()
        b = Chase_Change_Data(a)
        print('chase_change',b)
        return b
    except:
        return False

# if __name__=='__main__':
#
#     # c  =InitAuto_Ai()
#     # a = Check_Config()
#     # b = Chase_Change_Data(a)
