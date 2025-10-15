import pyautogui
import time
import logging
import pyperclip

class ChangeAutoModel(object):
    '''
    :param duser--倒爷登陆的用户名 dpwd--倒爷登陆的密码suser--数据库的用户名 spwd--数据库的密码,issuepath--导账采集的来源数据列表，picpath--模板图片位置
    :重要提示：参数从配置文件里拿取
    '''
    def __init__(self,duser,dpwd,suser,spwd,host,outputpath,picpath,taskid):
        self._duser = duser
        self._dpwd = dpwd
        self._suser = suser
        self._spwd = spwd
        self._host = host
        self._outputpath = outputpath
        self._picpath = picpath
        self._taskid = taskid
    def _GetPosition(self,imgpath,confident):
        location = pyautogui.locateCenterOnScreen(imgpath, confidence=confident)
        return location
    def _FindIcon(self):
        iconpath = self._picpath["iconpath"]
        iconlocation = self._GetPosition(iconpath,0.7)
        return iconlocation
    def _FindLogin(self):
        loginpath = self._picpath["loginpath"]
        loginlocation = self._GetPosition(loginpath,0.7)
        return loginlocation
    def _FindDuser(self):
        duserpath = self._picpath["duserpath"]
        duserlocation = self._GetPosition(duserpath,0.8)
        return duserlocation
    def _FindDpwd(self):
        dpwdpath = self._picpath["dpwdpath"]
        dpwdlocation = self._GetPosition(dpwdpath,0.8)
        return dpwdlocation
    def _FindLogBtn(self):
        dpwdpath = self._picpath["loginbtnpath"]
        dpwdlocation = self._GetPosition(dpwdpath,0.8)
        return dpwdlocation
    def _FindMainWin(self):
        mainwinpath = self._picpath["mainwinpath"]
        mainwinlocation = self._GetPosition(mainwinpath,0.7)
        return mainwinlocation
    def _FindChosefile(self):
        chosefilepath = self._picpath["chosefilepath"]
        chosefilelocation = self._GetPosition(chosefilepath,0.8)
        return chosefilelocation
    def _FindChoseKK(self):
        chosekkpath = self._picpath["chosekkpath"]
        chosekklocation = self._GetPosition(chosekkpath,0.8)
        return chosekklocation
    def _FindChoseaugfile(self):
        choseaugpath = self._picpath["choseaugpath"]
        choseauglocation = self._GetPosition(choseaugpath,0.8)
        return choseauglocation
    def _FindNoneAug(self):
        noneaugpath = self._picpath["noneaugpath"]
        noneauglocation = self._GetPosition(noneaugpath, 0.8)
        return noneauglocation
    def _FindOpenbtn(self):
        openbtnpath = self._picpath["openbtnpath"]
        openbtnlocation = self._GetPosition(openbtnpath, 0.8)
        return openbtnlocation
    def _FindChoseOK(self):
        choseokpath = self._picpath["choseokpath"]
        choseoklocation = self._GetPosition(choseokpath, 0.9)
        return choseoklocation
    def _FindStartBtn(self):
        startbtnpath = self._picpath["startbtnpath"]
        startbtnlocation = self._GetPosition(startbtnpath, 0.9)
        return startbtnlocation
    def _GetNoneBase(self):
        nonebasepath = self._picpath["nonebasepath"]
        nonebaselocation = self._GetPosition(nonebasepath, 0.9)
        return nonebaselocation
    def _FindOKCanlebtn(self):
        okcanclepath = self._picpath["okcanclepath"]
        okcanclelocation = self._GetPosition(okcanclepath, 0.9)
        return okcanclelocation
    def _FindChangeFinish1(self):
        changefinish1path = self._picpath["changefinish1path"]
        changefinish1location = self._GetPosition(changefinish1path,0.8)
        return changefinish1location
    def _FindChangeFinish2(self):
        changefinish2path = self._picpath["changefinish2path"]
        changefinish2location = self._GetPosition(changefinish2path,0.8)
        return changefinish2location
    def _FindChangeFinish3(self):
        changefinish3path = self._picpath["changefinish3path"]
        changefinish3location = self._GetPosition(changefinish3path,0.8)
        return changefinish3location
    def _FindChangeFinish4(self):
        changefinish4path = self._picpath["changefinish4path"]
        changefinish4location = self._GetPosition(changefinish4path,0.9)
        return changefinish4location
    def _FindSUser(self):
        sqluserpath = self._picpath["sqluserpath"]
        sqluserlocation = self._GetPosition(sqluserpath,0.8)
        return sqluserlocation
    def _FindSPwd(self):
        sqlpwdpath = self._picpath["sqlpwdpath"]
        sqlpwdlocation = self._GetPosition(sqlpwdpath,0.8)
        return sqlpwdlocation
    def _FindOutput(self):
        outputpath = self._picpath["outputpath"]
        outputlocation = self._GetPosition(outputpath,0.8)
        return outputlocation
    def _FindSqlTestbtn(self):
        sqltestpath = self._picpath["sqltestpath"]
        sqltestlocation = self._GetPosition(sqltestpath,0.8)
        return sqltestlocation
    def _FindSql_Succ(self):
        sqlconsuccpath = self._picpath["sqlconsuccpath"]
        sqlconsucclocation = self._GetPosition(sqlconsuccpath,0.8)
        return sqlconsucclocation
    def _FindSql_Failed(self):
        sqlconfailpath = self._picpath["sqlconfailpath"]
        sqlconsucclocation = self._GetPosition(sqlconfailpath,0.8)
        return sqlconsucclocation
    def _FindNonelist(self):
        nonelistpath = self._picpath["nonelistpath"]
        nonelistlocation = self._GetPosition(nonelistpath, 0.8)
        return nonelistlocation
    def _FindSqlnamebtn(self):
        sqlnamebtnpath = self._picpath["sqlnamebtnpath"]
        sqlbtnnamelocation = self._GetPosition(sqlnamebtnpath,0.8)
        return sqlbtnnamelocation
    def _FindConecting(self):
        connectingpath = self._picpath["connectingpath"]
        connectinglocation = self._GetPosition(connectingpath,0.8)
        return connectinglocation
    def _FindOKbtn(self):
        okpath = self._picpath["okpath"]
        oklocation = self._GetPosition(okpath,0.8)
        return oklocation
    def _FindReload(self):
        reloadpath = self._picpath["reloadpath"]
        reloadlocation = self._GetPosition(reloadpath,0.8)
        return reloadlocation
    def _FindChase(self):
        chasepath = self._picpath["chasepath"]
        chaselocation = self._GetPosition(chasepath,0.8)
        return chaselocation
    def _FindChaseMenu(self):
        chasemenupath = self._picpath["chasemenupath"]
        chasemenulocation = self._GetPosition(chasemenupath,0.8)
        return chasemenulocation
    def _FindChaseAll(self):
        chaseallpath = self._picpath["chaseallpath"]
        chasealllocation = self._GetPosition(chaseallpath,0.9)
        return chasealllocation
    def _FindChoseAll(self):
        choseallpath = self._picpath["choseallpath"]
        chosealllocation = self._GetPosition(choseallpath,0.9)
        return chosealllocation
    def _FindChoseAll_OK(self):
        choseallokpath = self._picpath["choseallokpath"]
        chosealloklocation = self._GetPosition(choseallokpath,0.8)
        return chosealloklocation
    def _FindChaseFinish(self):
        chasefinishpath = self._picpath["chasefinishpath"]
        chasefinishlocation = self._GetPosition(chasefinishpath, 0.9)
        return chasefinishlocation
    def _FindChaseFinish2(self):
        chasefinish2path = self._picpath["chasefinish2path"]
        chasefinish2location = self._GetPosition(chasefinish2path, 0.6)
        return chasefinish2location
    def _FindDBListChose(self):
        dblchosepath = self._picpath["dblchosepath"]
        dblchoselocation = self._GetPosition(dblchosepath,0.7)
        return dblchoselocation
    def OpenCg(self):
        iconpos = self._FindIcon()
        logging.info('开始寻找图标')
        if iconpos:
            print(iconpos)
            iconclick = pyautogui.doubleClick(iconpos)
            logging.info('双击打开图标成功')
            return True
        else:
            logging.warning('没有找到图标，失败')
            return False
    def LoginCg(self):
        loginpos = self._FindLogin()
        duserpos = self._FindDuser()
        dpwdpos = self._FindDpwd()
        loginbtnpos = self._FindLogBtn()
        print(loginpos)
        logging.info('开始寻找登录页面')
        if loginpos:
            pyperclip.copy(str(self._duser))
            click_duser = pyautogui.click(duserpos, button='left')
            select_all_user = pyautogui.hotkey('ctrl', 'a')
            paste_user = pyautogui.hotkey('ctrl', 'v')
            press_user = pyautogui.press('enter')
            time.sleep(1)
            pyperclip.copy(str(self._dpwd))
            click_dupwd = pyautogui.click(dpwdpos, button='left')
            select_all_pwd = pyautogui.hotkey('ctrl', 'a')
            paste_pwd = pyautogui.hotkey('ctrl', 'v')
            press_pwd = pyautogui.press('enter')
            time.sleep(1)
            login_btn = pyautogui.click(loginbtnpos, button='left')
            time.sleep(2)
            mainwinpos = self._FindMainWin()
            print(mainwinpos)
            logging.info('开始寻找主界面')
            if mainwinpos:
                logging.info('寻找到主界面')
                return True
            else:
                logging.warning('没有找到程序主界面')
                return False
        else:
            logging.warning('没有找到登录主界面')
            return False
    def ChoseAug(self):
        mainChangepos = self._FindMainWin()
        print('mainChangepos',mainChangepos)
        logging.info('寻找程序主界面')
        if mainChangepos:
            # 修改保存路径
            logging.info('找到程序主界面')
            time.sleep(5)
            chosefilepos = self._FindChosefile()
            logging.info('寻找【打开目录】按钮')
            if chosefilepos:
                logging.info('找到【打开目录】按钮')
                click_save = pyautogui.click(chosefilepos, button='left')
                time.sleep(5)
                chosekkpos = self._FindChoseKK()
                logging.info('寻找输入路径的框')
                choseaugpos = chosekkpos +(300,0)
                if chosekkpos:
                    logging.info('找到输入路径的框')
                    time.sleep(5)
                    choseaugfilepos = self._FindChoseaugfile()
                    logging.info('寻找AUG目录')
                    print('选择aug',choseaugfilepos)
                    if choseaugfilepos:
                        # 输入路径点打开
                        logging.info('找到AUG目录，输入目录')
                        # click_aug_file = pyautogui.click(choseaugfilepos, button='left')
                        time.sleep(1)
                        pyperclip.copy(str(self._outputpath))
                        click_aug_file = pyautogui.click(choseaugfilepos, button='left')
                        select_all_aug = pyautogui.hotkey('ctrl', 'a')
                        paste_aug = pyautogui.hotkey('ctrl', 'v')
                        openpos = self._FindOpenbtn()
                        click_open = pyautogui.click(openpos, button='left')
                        # press_aug_file = pyautogui.press('enter')
                        time.sleep(3)
                        # 先判断是不是没有文件
                        check_none_aug = self._FindNoneAug()
                        logging.info('判断是否没有AUG文件')
                        if not check_none_aug:
                            click_aug_kk = pyautogui.click(choseaugpos, button='left')
                            select_all_aug = pyautogui.hotkey('ctrl','a')
                            time.sleep(1)
                            logging.info('全选AUG文件')
                            openpos = self._FindOpenbtn()
                            logging.info('寻找【打开】按钮')
                            if openpos:
                                logging.info('找到【打开】按钮')
                                click_open = pyautogui.click(openpos, button='left')
                                logging.info('判断有没有打开成功')
                                mark = True
                                while mark:
                                    chose_aug_ok_pos = self._FindChoseOK()
                                    if not chose_aug_ok_pos:
                                        mark = False
                                    else:
                                        time.sleep(0.5)
                                logging.info('打开成功')
                                return True
                            else:
                                logging.warning('没有找到【打开】按钮')
                                return False
                        else:
                            logging.warning('没有找到AUG文件')
                            return False
                    else:
                        logging.warning('没有找到AUG目录框')
                        return False
            else:
                logging.warning('没有找到【打开目录】按钮')
                return False
        else:
            logging.warning('没有找到主程序界面')
            return False
    def StartChange(self):
        startbtnpos = self._FindStartBtn()
        logging.info('寻找【开始转换】按钮')
        if startbtnpos:
            # 选择对应的模式
            click_start = pyautogui.click(startbtnpos, button='left')
            time.sleep(1)
            nonebase =self._GetNoneBase()
            print('none',nonebase)
            logging.info('判断是否没有模板')
            if nonebase == None:
                logging.info('有模板')
                mark = True
                while mark:
                    change_finish1 =  self._FindChangeFinish1()
                    change_finish2 = self._FindChangeFinish2()
                    change_finish3 = self._FindChangeFinish3()
                    change_finish4 = self._FindChangeFinish4()
                    if change_finish1 and change_finish2 and change_finish3 and change_finish4:
                        mark = False
                    else:
                        print('finish1', change_finish1, 'finish2', change_finish2, 'finish3', change_finish3, 'finish4',change_finish4)
                        time.sleep(0.5)
                        print ('Finally')
                logging.info('转换结束')
                return True
            else:
                logging.info('没有模板')
                ok_cancle_btn = self._FindOKCanlebtn()
                click_ok_cancle = pyautogui.click(ok_cancle_btn, button='left')
                time.sleep(3)
                logging.warning('因为没有模板，转换结束')
                return False
        else:
            logging.warning('没有找到开始转换按钮')
            return False
    def Changing(self):
        # 打开
        open = self.OpenCg()
        if open == False:
            return False
        else:
            time.sleep(3)
            # 登录
            login =self.LoginCg()
            if login == False:
                return False
            else:
                # 选择
                changesavepath = self.ChoseAug()
                time.sleep(3)
                if changesavepath == False:
                    return False
                else:
                    # 转换
                    time.sleep(3)
                    startchange = self.StartChange()
                    if startchange == False:
                        return False
                    else:
                        return True

if __name__ == '__main__':
    pass
    duser = '13807060231'
    dpwd = 'Chanjet@009'
    suser = 'sa'
    spwd = '123'
    host = '127.0.0.1'
    issue = r'D:\DaoAutoGui\output'
    mode = 'test'
    picpath = {"iconpath":"D:\\DaoAutoGui\\img\\CHANGE_ICON.png",
               "mainwinpath":"D:\\DaoAutoGui\\img\\CHANGE_MAIN.png",
               "loginpath":'D:\\DaoAutoGui\\img\\CHANGE_LOGIN.png',
               "duserpath":'D:\\DaoAutoGui\\img\\CHANGE_USER.png',
               "dpwdpath":"D:\\DaoAutoGui\\img\\CHANGE_PWD.png",
               "loginbtnpath":"D:\\DaoAutoGui\\img\\CHANGE_LOGIN_BTN.png",
               "chosefilepath":'D:\\DaoAutoGui\\img\\CHANGE_FILE.png',
               "chosekkpath": "D:\\DaoAutoGui\\img\\CHANGE_KK.png",
               "choseaugpath":"D:\\DaoAutoGui\\img\\CHANGE_AUG_FILE.png",
               "openbtnpath":"D:\\DaoAutoGui\\img\\CHANGE_OPEN.png",
               "choseokpath": "D:\\DaoAutoGui\\img\\CHANGE_AUG_NO.png",
               "startbtnpath":"D:\\DaoAutoGui\\img\\AUG_START_BTN.png",
               "okpath":"D:\\DaoAutoGui\\img\\OK.png",
               "changefinish1path":"D:\\DaoAutoGui\\img\\CHANGE_FINISH_1.png",
               "changefinish2path":"D:\\DaoAutoGui\\img\\CHANGE_FINISH_2.png",
               "changefinish3path":"D:\\DaoAutoGui\\img\\CHANGE_FINISH_3.png",
               "changefinish4path":"D:\\DaoAutoGui\\img\\CHANGE_FINISH_4.png",
               "nonebasepath":"D:\\DaoAutoGui\\img\\NONE_BASE.png",
               "okcanclepath":"D:\\DaoAutoGui\\img\\OK_CANCLE_BTN.png"
    }
    taskid = '123'
    # # kill进程
    # name = 'P_DataConvert.exe'
    # kills = kill_prosse(name)
    # 打开
    CgAI = ChangeAutoModel(duser,dpwd,suser,spwd,host,issue,picpath,taskid)
    open = CgAI.OpenCg()
    time.sleep(3)
    # print('open',open)
    # # 登录
    login = CgAI.LoginCg()
    time.sleep(2)
    # 选择
    changesavepath = CgAI.ChoseAug()
    time.sleep(2)
    # # 转换
    # startchange = CgAI.StartChange()
    # print('startchange',startchange)
    # # 关闭
    # kills =kill_prosse(name)
    # taskid = '123'
    # CgAI = ChangeAutoModel(duser, dpwd, suser, spwd, host, issue, picpath,taskid).ChoseAug()
    #
