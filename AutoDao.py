import pyautogui
import time
import pyperclip
import logging

class DaoAutoModel(object):
    '''
    :param duser--倒爷登陆的用户名 dpwd--倒爷登陆的密码suser--数据库的用户名 spwd--数据库的密码,issuepath--导账采集的来源数据列表，picpath--模板图片位置
    :重要提示：参数从配置文件里拿取
    '''
    def __init__(self,duser,dpwd,suser,spwd,host,outputpath,picpath,mode,taskid):
        self._duser = duser
        self._dpwd = dpwd
        self._suser = suser
        self._spwd = spwd
        self._host = host
        self._outputpath = outputpath
        self._picpath = picpath
        self._mode = mode
        self._taskid = taskid
    def Chose_mode(self):
        if self._mode == 'U8_T3':
            modevalue = self.DAO_U8_T3_AUTO_MODE()
            return modevalue
        elif self._mode == 'U8_V10':
            modevalue = self.DAO_U8_V10_AUTO_MODE()
            return modevalue
        elif self._mode == 'T+':
            modevalue = self.DAO_Tplus_AUTO_MODE()
            return modevalue
        elif self._mode == 'Kis':
            modevalue = self.DAO_Kis_AUTO_MODE()
            return modevalue
        else:
            return [False,'Other']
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
    def _FindMode(self):
        modepath = self._picpath["modepath"]
        modelocation = self._GetPosition(modepath,0.8)
        return modelocation
    def _FindLeft(self):
        leftpath = self._picpath["leftpath"]
        leftlocation = self._GetPosition(leftpath, 0.8)
        return leftlocation
    def _FindModeWin(self):
        modewinpath = self._picpath["modewinpath"]
        modewinlocation = self._GetPosition(modewinpath,0.8)
        return modewinlocation
    def _FindSQLServerConnect(self):
        sqlserverconpath = self._picpath["sqlserverconpath"]
        sqlserverconlocation = self._GetPosition(sqlserverconpath, 0.8)
        return sqlserverconlocation
    def _FindSQLConMenu(self):
        sqlconmenupath = self._picpath["sqlconmenupath"]
        sqlconmenulocation = self._GetPosition(sqlconmenupath, 0.8)
        return sqlconmenulocation
    def _FindSQLconBtn(self):
        sqlconbtnpath = self._picpath["sqlconbtnpath"]
        sqlconbtnlocation = self._GetPosition(sqlconbtnpath, 0.9)
        return sqlconbtnlocation
    def _FindHost(self):
        hostpath = self._picpath["hostpath"]
        hostlocation = self._GetPosition(hostpath,0.8)
        return hostlocation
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
    def _FindReloadYear(self):
        reloadyearpath = self._picpath["reloadyearpath"]
        reloadyearlocation = self._GetPosition(reloadyearpath, 0.8)
        return reloadyearlocation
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
    def _FindChaseFinish3(self):
        chasefinish3path = self._picpath["chasefinish3path"]
        chasefinish3location = self._GetPosition(chasefinish3path, 0.6)
        return chasefinish3location
    def _FindDBListChose(self):
        dblchosepath = self._picpath["dblchosepath"]
        dblchoselocation = self._GetPosition(dblchosepath,0.7)
        return dblchoselocation
    def OpenDy(self):
        iconpos = self._FindIcon()
        logging.info('寻找图标')
        if iconpos:
            logging.info('找到图标')
            iconclick = pyautogui.doubleClick(iconpos)
            logging.info('双击打开图标')
            return True
        else:
            logging.warning('没有找到图标')
            return False
    def LoginDy(self):
        time.sleep(2)
        loginpos = self._FindLogin()
        duserpos = self._FindDuser()
        dpwdpos = self._FindDpwd()
        loginbtnpos = self._FindLogBtn()
        logging.info('寻找登录界面')
        print(loginpos,duserpos,dpwdpos)
        if loginpos:
            pyperclip.copy(str(self._duser))
            click_user = pyautogui.click(duserpos, button='left')
            select_all_user = pyautogui.hotkey('ctrl', 'a')
            paste_user = pyautogui.hotkey('ctrl', 'v')
            press_user = pyautogui.press('enter')
            pyperclip.copy(str(self._dpwd))
            click_dupwd = pyautogui.click(dpwdpos, button='left')
            select_all_pwd = pyautogui.hotkey('ctrl', 'a')
            paste_pwd = pyautogui.hotkey('ctrl', 'v')
            press_pwd = pyautogui.press('enter')
            login_btn = pyautogui.click(loginbtnpos, button='left')
            logging.info('找到登录界面')
            time.sleep(3)
            # 找到登录界面
            mainwinpos = self._FindMainWin()
            logging.info('寻找主界面')
            if mainwinpos:
                logging.info('找到主界面')
                return True
            else:
                logging.warning('没有找到主界面')
                return False
        else:
            logging.info('登录界面的pos', loginpos)
            logging.warning('没有找到登录界面')
            return False
    def LeftMenu(self):
        leftpos = self._FindLeft()
        print('leftpos', leftpos)
        logging.info('寻找左侧产品菜单栏')
        if leftpos:
            click_left = pyautogui.click(leftpos, button='left')
            time.sleep(1)
            logging.info('找到左侧产品菜单栏')
            modepos = self._FindMode()
            logging.info('寻找对应产品模式按钮')
            if modepos:
                logging.info('找到对应产品模式按钮')
                return True
            else:
                logging.warning('没有找到对应产品的按钮')
                return False
        else:
            logging.warning('没有左侧菜单栏')
            return False
    def ChoseMode(self):
        modepos = self._FindMode()
        logging.info('寻找对应产品的按钮')
        print('modepos',modepos)
        if modepos:
            logging.info('找到对应产品的按钮')
            click_mode =  pyautogui.click(modepos, button='left')
            time.sleep(2)
            modewinpos = self._FindModeWin()
            logging.info('寻找对应产品采集的主界面')
            if modewinpos:
                logging.info('找到对应产品采集的主界面')
                return True
            else:
                logging.warning('没有找到对应产品采集的主界面')
                return False
        else:
            logging.warning('没有找到对应的产品的按钮')
            return False
    def SqlSetting(self):
        logging.info('寻找对应的产品主界面')
        modewinpos = self._FindModeWin()
        if modewinpos:
            logging.info('找到对应的产品主界面')
            hostpos = self._FindHost() + (120, 0)
            sqluserpos = self._FindSUser() + (120, 0)
            sqlpwdpos = self._FindSPwd() + (120, 0)

            outputpos = self._FindOutput() + (65, 0)
            sqlmodepos = self._FindSQLServerConnect()
            print('modewinpos',modewinpos)

            logging.info('寻找对应的采集模式')
            # 选择对应的模式
            click_sqlmode = pyautogui.click(sqlmodepos, button='left')
            time.sleep(0.5)
            sqlmenupos = self._FindSQLConMenu()
            sqlbtnpos = self._FindSQLconBtn()
            if sqlmenupos:
                logging.info('找到对应的采集模式')
                # 选择数据库连接模式
                click_sqlbtn = pyautogui.click(sqlbtnpos, button='left')
                time.sleep(1)
                # 输入IP按回车
                pyperclip.copy(str(self._host))
                click_host = pyautogui.click(hostpos, button='left')
                select_all = pyautogui.hotkey('ctrl','a')
                paste_host = pyautogui.hotkey('ctrl', 'v')
                press_host = pyautogui.press('enter')
                logging.info('输入IP')
                time.sleep(1)
                # 输入user按回车
                pyperclip.copy(str(self._suser))
                click_suser = pyautogui.click(sqluserpos, button='left')
                select_all = pyautogui.hotkey('ctrl', 'a')
                paste_suser = pyautogui.hotkey('ctrl', 'v')
                press_suser = pyautogui.press('enter')
                time.sleep(1)
                logging.info('输入SA用户')
                # 输入pwd按回车
                pyperclip.copy(str(self._spwd))
                click_spwd = pyautogui.click(sqlpwdpos, button='left')
                select_all = pyautogui.hotkey('ctrl', 'a')
                paste_spwd = pyautogui.hotkey('ctrl', 'v')
                press_spwd = pyautogui.press('enter')
                time.sleep(1)
                logging.info('输入密码')
                # 输出路径输入
                pyperclip.copy(str(self._outputpath))
                click_output = pyautogui.click(outputpos, button='left')
                select_all_output = pyautogui.hotkey('ctrl','a')
                paste_output = pyautogui.hotkey('ctrl', 'v')
                press_output = pyautogui.press('enter')
                logging.info('输入输出路径')
                return True
            else:
                logging.warning('没有找到对应的采集模式')
                return False
        else:
            logging.warning('没有找到产品采集的主界面')
            return False
    def SqlTest(self):
        sqltestpos = self._FindSqlTestbtn()
        logging.info('寻找数据测试的按钮')
        if sqltestpos:
            click_sqltest =  pyautogui.click(sqltestpos, button='left')
            time.sleep(3)
            logging.info('找到数据库测试按钮，并点击')
            mark = True
            while mark:
                connectingpos = self._FindConecting()
                if connectingpos:
                    time.sleep(3)
                else:
                    mark = False
            logging.info('判断数据连接是否成功')
            success_box = self._FindSql_Succ()
            if success_box:
                okpos = self._FindOKbtn()
                click_ok = pyautogui.click(okpos, button='left')
                logging.info('数据连接成功')
                return True
            else:
                okpos = self._FindOKbtn()
                click_ok = pyautogui.click(okpos, button='left')
                time.sleep(3)
                okpos = self._FindOKbtn()
                click_ok = pyautogui.click(okpos, button='left')
                logging.warning('数据连接失败')
                return False
        else:
            logging.warning('没有找到测试连接按钮')
            return False
    def Reload(self):
        reloadpos = self._FindReload()
        logging.info('寻找读取按钮')
        if reloadpos:
            click_reload = pyautogui.click(reloadpos, button='left')
            time.sleep(1)
            logging.info('找到读取按钮')
            mark = True
            while mark:
                connectingpos = self._FindConecting()
                if connectingpos:
                    time.sleep(1)
                else:
                    mark = False
            #点击边上，跳过读取的列表
            time.sleep(1)
            failedbox = self._FindSql_Failed()
            logging.info('判断是否读取成功')
            Nonebox = self._FindNonelist()
            if failedbox:
                okpos = self._FindOKbtn()
                click_ok = pyautogui.click(okpos, button='left')
                logging.warning('读取失败连接失败')
                return False
            elif Nonebox:
                okpos = self._FindOKbtn()
                click_out = pyautogui.click(okpos, button='left')
                logging.warning('读取失败没有列表')
                return False
            else:
                sqlnamebtnpos = self._FindSqlnamebtn()
                click_out = pyautogui.click(sqlnamebtnpos, button='left')
                logging.info('读取成功')
                return True
        else:
            logging.warning('没有找到读取按钮')
            return False
    def ReloadYear(self):
        reload_year_pos = self._FindReloadYear()
        logging.info('寻找【读取年度】按钮')
        if reload_year_pos:
            logging.info('找到【读取年度】按钮')
            click_reload_year = pyautogui.click(reload_year_pos, button='left')
            time.sleep(1)
            mark = True
            while mark:
                connectingpos = self._FindConecting()
                if connectingpos:
                    time.sleep(1)
                else:
                    mark = False
            # 点击边上，跳过读取的列表
            time.sleep(1)
            failedbox = self._FindSql_Failed()
            Nonebox = self._FindNonelist()
            logging.info('判断是否读取年度成功')
            if failedbox:
                okpos = self._FindOKbtn()
                click_ok = pyautogui.click(okpos, button='left')
                logging.warning('读取年度失败，连接失败')
                return False
            elif Nonebox:
                okpos = self._FindOKbtn()
                click_out = pyautogui.click(okpos, button='left')
                logging.warning('读取年度失败，没有列表')
                return False
            else:
                sqlnamebtnpos = self._FindSqlnamebtn()
                click_out = pyautogui.click(sqlnamebtnpos, button='left')
                logging.info('读取年度成功')
                return True
        else:
            logging.warning('没有找到读取年度按钮')
            return False
    def ChaseData(self):
        logging.info('寻找批量转换菜单')
        chasepos = self._FindChase()
        if chasepos:
            chasepos = chasepos+(80,0)
            click_chase = pyautogui.click(chasepos, button='left')
            time.sleep(1)
            logging.info('找到批量转换菜单')
            chasemenupos = self._FindChaseMenu()
            logging.info('寻找批量转换按钮')
            if chasemenupos:
                chaseallpos = self._FindChaseAll()
                click_chase_all = pyautogui.click(chaseallpos, button='left')
                time.sleep(1)
                logging.info('找到批量转换按钮')
                dblistchasepos = self._FindDBListChose()
                logging.info('寻找全选按钮')
                if dblistchasepos:
                    checkbox_choseall = self._FindChoseAll()
                    click_choseall = pyautogui.click(checkbox_choseall, button='left')
                    choseall_okpos = self._FindChoseAll_OK()
                    choseall_ok = pyautogui.click(choseall_okpos, button='left')
                    time.sleep(1)
                    logging.info('全选开始采集')
                    mark = True
                    timer = 0
                    while mark:
                        chosefinish1 = self._FindChaseFinish()
                        chosefinish2 = self._FindChaseFinish2()
                        chosefinish3 = self._FindChaseFinish3()
                        print('timer',timer,chosefinish1,chosefinish2,chosefinish3)
                        if chosefinish1 and chosefinish2 and chosefinish3:
                            mark = False
                        elif chosefinish1 and chosefinish2 and timer <=120:
                            time.sleep(0.5)
                            timer += 0.5
                        elif chosefinish1 and chosefinish2 and timer >120:
                            mark = False
                        else:
                            time.sleep(0.5)
                    logging.info('采集成功')
                    return True
                else:
                    logging.warning('没有找到全选按钮')
                    return False
            else:
                logging.warning('没有找到批量采集按钮')
                return False
        else:
            logging.warning('没有找到批量采集菜单')
            return False
    def DAO_U8_T3_AUTO_MODE(self):
        logging.info('U8_T3模式开始采集')
        #先打开图标
        open = self.OpenDy()
        # if open ==False:
        #     Alert0 = pyautogui.alert(text='没有找到倒爷图标!', title='警告', button=['OK'])
        #     if Alert0 == 'OK':
        #         return False
        if open==False:
            return  [False,'Error0']
        else:
            #再登录
            time.sleep(3)
            login = self.LoginDy()
        # if login == False:
        #     Alert1 = pyautogui.alert(text='没有找到登录界面!', title='警告', button=['OK'])
        #     if Alert1 == 'OK':
        #         return False
            if login == False:
                return [False, 'Error1']
        #再选择模式
            else:
                time.sleep(3)
                OpenMode =  self.ChoseMode()
        # if OpenMode == False:
        #     Alert2 = pyautogui.alert(text='没有找到U8_T3模式按钮!', title='警告', button=['OK'])
        #     if Alert2 == 'OK':
        #         return False
                if OpenMode ==False:
                    return [False, 'Error2']
                    #填写数据库配置
                else:
                    time.sleep(3)
                    Sqlsetting =  self.SqlSetting()
        # if Sqlsetting == False:
        #     Alert3 = pyautogui.alert(text='没有找到数据库配置界面!', title='警告', button=['OK'])
        #     if Alert3 == 'OK':
        #         return False
        # 测试数据库链接
                    if Sqlsetting == False:
                        return [False, 'Error3']
                    else:
                        time.sleep(3)
                        Sqltest =  self.SqlTest()
        # if Sqltest == False:
        #     Alert4 = pyautogui.alert(text='测试数据库连接失败，请修改配置后重新开始!', title='警告', button=['OK'])
        #     if Alert4 == 'OK':
        #         return False
                        if Sqltest == False:
                            return [False, 'Error4']
                        else:
                            # 读取数据库
                            time.sleep(3)
                            Reload =  self.Reload()
        # if Reload == False:
        #     Alert5 = pyautogui.alert(text='读取数据库失败', title='警告',button=['OK'])
        #     if Alert5 == 'OK':
        #         return False
                            if Reload == False:
                                return [False, 'Error5']
                            else:
                                time.sleep(3)
                                ChaseData =  self.ChaseData()
        # if ChaseData == False:
        #     Alert6 = pyautogui.alert(text='输出AUD失败', title='警告', button=['OK'])
        #     if Alert6 == 'OK':
        #         return False
        # Alert7 = pyautogui.alert(text='采集完毕', title='提示', button=['OK'])
                                if ChaseData == False:
                                    return [False, 'Error7']
                                else:
                                    return [True,'OK']
    def DAO_U8_V10_AUTO_MODE(self):
        logging.info('U8_V10模式开始采集')
        # 先打开图标
        open = self.OpenDy()
        # if open == False:
        #     Alert0 = pyautogui.alert(text='没有找到倒爷图标!', title='警告', button=['OK'])
        #     if Alert0 == 'OK':
        #         return False
        # 再登录
        if open == False:
            return [False,'Error0']
        else:
            time.sleep(3)
            login = self.LoginDy()
        # if login == False:
        #     Alert1 = pyautogui.alert(text='没有找到登录界面!', title='警告', button=['OK'])
        #     if Alert1 == 'OK':
        #         return False
            if login == False:
                return [False, 'Error1']
            else:
                time.sleep(3)
                OpenMode = self.ChoseMode()
        # if OpenMode == False:
        #     Alert2 = pyautogui.alert(text='没有找到U8_T+模式按钮!', title='警告', button=['OK'])
        #     if Alert2 == 'OK':
        #         return False
                if OpenMode == False:
                    return [False, 'Error2']
        # 填写数据库配置
                else:
                    time.sleep(3)
                    Sqlsetting = self.SqlSetting()
        # if Sqlsetting == False:
        #     Alert3 = pyautogui.alert(text='没有找到数据库配置界面!', title='警告', button=['OK'])
        #     if Alert3 == 'OK':
        #         return False
                    if Sqlsetting == False:
                        return [False, 'Error3']
                    else:
        # 测试数据库链接
                        time.sleep(3)
                        Sqltest = self.SqlTest()
        # if Sqltest == False:
        #     Alert4 = pyautogui.alert(text='测试数据库连接失败，请修改配置后重新开始!', title='警告', button=['OK'])
        #     if Alert4 == 'OK':
        #         return False
                        if Sqltest == False:
                            return [False, 'Error4']
                        else:
                            # 读取数据库
                            time.sleep(3)
                            Reload = self.Reload()
        # if Reload == False:
        #     Alert5 = pyautogui.alert(text='读取数据库失败', title='警告', button=['OK'])
        #     if Alert5 == 'OK':
        #         return False
                            if Reload == False:
                                return [False, 'Error5']
                            else:
                                time.sleep(3)
                                Reloadyear = self.ReloadYear()
        # if Reloadyear == False:
        #     Alert6 = pyautogui.alert(text='读取年度失败', title='警告', button=['OK'])
        #     if Alert6 == 'OK':
        #         return False
                                if Reloadyear == False:
                                    return [False, 'Error6']
                                else:
                                    time.sleep(3)
                                    ChaseData = self.ChaseData()
        # if ChaseData == False:
        #     Alert7 = pyautogui.alert(text='输出AUD失败', title='警告', button=['OK'])
        #     if Alert7 == 'OK':
        #         return False
        # Alert8 = pyautogui.alert(text='采集完毕', title='提示', button=['OK'])
                                    if ChaseData == False:
                                        return [False, 'Error7']
                                    else:
                                        return [True,'OK']
    def DAO_Tplus_AUTO_MODE(self):
        logging.info('T+模式开始采集')
        # 先打开图标
        open = self.OpenDy()
        # if open == False:
        #     Alert0 = pyautogui.alert(text='没有找到倒爷图标!', title='警告', button=['OK'])
        #     if Alert0 == 'OK':
        #         return False
        if open == False:
            return [False,'Error0']
        # 再登录
        else:
            time.sleep(3)
            login = self.LoginDy()
        # if login == False:
        #     Alert1 = pyautogui.alert(text='没有找到登录界面!', title='警告', button=['OK'])
        #     if Alert1 == 'OK':
        #         return False
            if login == False:
                return [False, 'Error1']
            else:
                OpenMode = self.ChoseMode()
        # if OpenMode == False:
        #     Alert2 = pyautogui.alert(text='没有找到U8_V10模式按钮!', title='警告', button=['OK'])
        #     if Alert2 == 'OK':
        #         return False
                if OpenMode == False:
                    return [False, 'Error2']
                else:
                    # 填写数据库配置
                    time.sleep(3)
                    Sqlsetting = self.SqlSetting()
        # if Sqlsetting == False:
        #     Alert3 = pyautogui.alert(text='没有找到数据库配置界面!', title='警告', button=['OK'])
        #     if Alert3 == 'OK':
        #         return False
                    if Sqlsetting == False:
                        return [False, 'Error3']
                    else:
                        # 测试数据库链接
                        time.sleep(3)
                        Sqltest = self.SqlTest()
        # if Sqltest == False:
        #     Alert4 = pyautogui.alert(text='测试数据库连接失败，请修改配置后重新开始!', title='警告', button=['OK'])
        #     if Alert4 == 'OK':
        #         return False
                        if Sqltest == False:
                            return [False, 'Error4']
                        else:
                            # 读取数据库
                            time.sleep(3)
                            Reload = self.Reload()
        # if Reload == False:
        #     Alert5 = pyautogui.alert(text='读取数据库失败', title='警告', button=['OK'])
        #     if Alert5 == 'OK':
        #         return False
                            if Reload == False:
                                return [False, 'Error5']
                            else:
                                time.sleep(3)
                                Reloadyear = self.ReloadYear()
        # if Reloadyear == False:
        #     Alert6 = pyautogui.alert(text='读取年度失败', title='警告', button=['OK'])
        #     if Alert6 == 'OK':
        #         return False
                                if Reloadyear == False:
                                    return [False, 'Error6']
                                else:
                                    time.sleep(3)
                                    ChaseData = self.ChaseData()
        # if ChaseData == False:
        #     Alert7 = pyautogui.alert(text='输出AUD失败', title='警告', button=['OK'])
        #     if Alert7 == 'OK':
        #         return False
        # Alert8 = pyautogui.alert(text='采集完毕', title='提示', button=['OK'])
                                    if ChaseData == False:
                                        return [False, 'Error7']
                                    else:
                                        return [True,'OK']
    def DAO_Kis_AUTO_MODE(self):
        logging.info('KIS模式开始采集')
        # 先打开图标
        open = self.OpenDy()
        # if open == False:
        #     Alert0 = pyautogui.alert(text='没有找到倒爷图标!', title='警告', button=['OK'])
        #     if Alert0 == 'OK':
        #         return False
        if open == False:
            return [False,'Error0']
        else:
        # 再登录
            time.sleep(3)
            login = self.LoginDy()
        # if login == False:
        #     Alert1 = pyautogui.alert(text='没有找到登录界面!', title='警告', button=['OK'])
        #     if Alert1 == 'OK':
        #         return False
            if login == False:
                return [False, 'Error1']
            else:
                time.sleep(3)
                #点击左边的窗口
                left = self.LeftMenu()
        # if left == False:
        #     Alert1 = pyautogui.alert(text='没有找到左侧页面!', title='警告', button=['OK'])
        #     if Alert1 == 'OK':
        #         return False
                if left == False:
                    return [False, 'Error8']
                else:
                    time.sleep(3)
                    OpenMode = self.ChoseMode()
        # if OpenMode == False:
        #     Alert2 = pyautogui.alert(text='没有找到U8_V10模式按钮!', title='警告', button=['OK'])
        #     if Alert2 == 'OK':
        #         return False
                    if OpenMode == False:
                        return [False, 'Error2']
                    else:
                        # 填写数据库配置
                        time.sleep(3)
                        Sqlsetting = self.SqlSetting()
        # if Sqlsetting == False:
        #     Alert3 = pyautogui.alert(text='没有找到数据库配置界面!', title='警告', button=['OK'])
        #     if Alert3 == 'OK':
        #         return False
                        if Sqlsetting == False:
                            return [False, 'Error3']
                        else:
                            # 测试数据库链接
                            time.sleep(3)
                            Sqltest = self.SqlTest()
        # if Sqltest == False:
        #     Alert4 = pyautogui.alert(text='测试数据库连接失败，请修改配置后重新开始!', title='警告', button=['OK'])
        #     if Alert4 == 'OK':
        #         return False
                            if Sqltest == False:
                                return [False, 'Error4']
                            else:
                                # 读取数据库
                                time.sleep(3)
                                Reload = self.Reload()
        # if Reload == False:
        #     Alert5 = pyautogui.alert(text='读取数据库失败', title='警告', button=['OK'])
        #     if Alert5 == 'OK':
        #         return False
                                if Reload == False:
                                    return [False, 'Error5']
                                else:
                                    time.sleep(3)
                                    Reloadyear = self.ReloadYear()
        # if Reloadyear == False:
        #     Alert6 = pyautogui.alert(text='读取年度失败', title='警告', button=['OK'])
        #     if Alert6 == 'OK':
        #         return False
                                    if Reloadyear == False:
                                        return [False, 'Error6']
                                    else:
                                        time.sleep(3)
                                        ChaseData = self.ChaseData()
        # if ChaseData == False:
        #     Alert7 = pyautogui.alert(text='输出AUD失败', title='警告', button=['OK'])
        #     if Alert7 == 'OK':
        #         return False
        # Alert8 = pyautogui.alert(text='采集完毕', title='提示', button=['OK'])
                                        if ChaseData == False:
                                            return [False, 'Error7']
                                        else:
                                            return [True,'OK']


if __name__ == '__main__':
    duser = '13807060231'
    dpwd = 'Chanjet@009'
    suser = 'sa'
    spwd = '123'
    host = '127.0.0.1'
    issue = r'D:\导爷\test'
    mode = 'kis'
    taskid = 123
    # img_path_1 = 'D:\\DaoAutoGui\\img\\Daomain.png'
    # img_path_2 = 'D:\\DaoAutoGui\\img\\DaoLogin.png'
    # img_path_3 = 'D:\\DaoAutoGui\\img\\DaoMainWindow.png'
    # img_path_4 = 'D:\\DaoAutoGui\\img\\U8_V10_Main.png'
    # img_path_user = 'D:\\DaoAutoGui\\img\\Daologin_user.png'
    # img_path_pwd = 'D:\\DaoAutoGui\\img\\Daologin_password.png'
    # img_path_btn = "D:\\DaoAutoGui\\img\\DaoLogin_loginbtn.png"
    # img_path_mode = "D:\\DaoAutoGui\\img\\U8_V10.png"
    picpath = {"iconpath":"D:\\DaoAutoGui\\img\\Daomain.png",
               "mainwinpath":"D:\\DaoAutoGui\\img\\DaoMainWindow.png",
               "loginpath":"D:\\DaoAutoGui\\img\\DaoLogin.png",
               "duserpath":"D:\\DaoAutoGui\\img\\Daologin_user.png",
               "dpwdpath":"D:\\DaoAutoGui\\img\\Daologin_password.png",
               "loginbtnpath":"D:\\DaoAutoGui\\img\\DaoLogin_loginbtn.png",
               "modepath":"D:\\DaoAutoGui\\img\\U8_T3.png",
               "modewinpath":"D:\\DaoAutoGui\\img\\U8_T3_Main.png",
               "hostpath":"D:\\DaoAutoGui\\img\\SQL_HOST.png",
               "sqluserpath":"D:\\DaoAutoGui\\img\\SQL_USER.png",
               "sqlpwdpath": "D:\\DaoAutoGui\\img\\SQL_PWD.png",
               "outputpath": "D:\\DaoAutoGui\\img\\OUTPUT.png",
               "sqltestpath":"D:\\DaoAutoGui\\img\\SQL_TEST.png",
               "sqlconsuccpath":"D:\\DaoAutoGui\\img\\SQL_TEST_SUCCESS.png",
               "okpath":"D:\\DaoAutoGui\\img\\OK.png",
               "connectingpath":"D:\\DaoAutoGui\\img\\CONNECTING.png",
               "reloadpath":"D:\\DaoAutoGui\\img\\Reload.png",
               "sqlnamebtnpath":"D:\\DaoAutoGui\\img\\SQL_BTN.png",
               "sqlconfailpath":"D:\\DaoAutoGui\\img\\SQL_FAILED.png",
               "chasepath":"D:\\DaoAutoGui\\img\\CHASE_DATA.png",
               "chasemenupath":"D:\\DaoAutoGui\\img\\CHASE_MENU.png",
               "chaseallpath":"D:\\DaoAutoGui\\img\\CHASE_ALL_MENU.png",
               "dblchosepath":"D:\\DaoAutoGui\\img\\DBLIST_CHOSE.png",
               "choseallokpath":"D:\\DaoAutoGui\\img\\CHOSEALL_OK.png",
               "choseallpath":"D:\\DaoAutoGui\\img\\CHOSE_ALL.png",
               "sqlserverconpath":"D:\\DaoAutoGui\\img\\SQLSERVER_Connect.png",
               "sqlconmenupath":"D:\\DaoAutoGui\\img\\SQL_CONMENU.png",
               "sqlconbtnpath":"D:\\DaoAutoGui\\img\\SQL_CONBTN.png",
               "nonelistpath":"D:\\DaoAutoGui\\img\\DBList_Not_Find.png",
               "chasefinishpath":"D:\\DaoAutoGui\\img\\CHASE_FINISH.png",
               "chasefinish2path": "D:\\DaoAutoGui\\img\\CHASE_FINISH_2.png",
               "chasefinish3path":"D:\\DaoAutoGui\\img\\FINISH_3.png"}
    DaoAI = DaoAutoModel(duser,dpwd,suser,spwd,host,issue,picpath,mode,taskid)
    open = DaoAI.OpenDy()
    time.sleep(1)
    login = DaoAI.LoginDy()
    time.sleep(1)
    # left = DaoAI.LeftMenu()
    # time.sleep(1)
    # print(left)
    # OpenMode = DaoAI.ChoseMode()
    # print(OpenMode)
    # time.sleep(1)
    # Sqlsetting =DaoAI.SqlSetting()
    # print(Sqlsetting)
    # time.sleep(1)
    # Sqltest = DaoAI.SqlTest()
    # time.sleep(1)
    # Reload = DaoAI.Reload()
    # print('Reload',Reload)
    # time.sleep(1)
    # # Reloadyear = DaoAI.ReloadYear()
    # # time.sleep(1)
    # # print(Reloadyear)
    # ChaseData = DaoAI.ChaseData()