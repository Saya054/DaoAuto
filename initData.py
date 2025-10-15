initConfig = r'''[DBConfig]
host = 127.0.0.1
user = sa
password = 123
driver = {SQL Server}

[DaoYeConfig]
loginuser = 13807060231
loginpwd = Chanjet@009

[JsonConfig]
modekeypath = D:\DaoAutoGui\modekey.json
imgpath = D:\DaoAutoGui\imgpath.json

[FileConfig]
outputpath = D:\DaoAutoGui\output
datapath = D:\自动化处理导账
temppath = D:\DaoAutoGui\temp
daooutpath = D:\导爷\setup.ini
changepath = D:\Daooutfile
outbakpath = D:\DaoAutoGui\backup

[ModeConfig]
mode1 = U8_T3
mode2 = U8_V10
mode3 = T+
mode4 = Kis

[OtherConfig]
version = 1.10 Beta
'''
initModeJson='''{
  "U8_V10":"U8",
   "U8_T3":"用友",
   "Kis":"金蝶",
   "T+":"T+"
}'''

initImgJson='''{
"U8_T3":{"iconpath":"D:\\DaoAutoGui\\img\\Daomain.png",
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
               "chasefinish3path":"D:\\DaoAutoGui\\img\\FINISH_3.png"},
  "U8_V10":{"iconpath":"D:\\DaoAutoGui\\img\\Daomain.png",
               "mainwinpath":"D:\\DaoAutoGui\\img\\DaoMainWindow.png",
               "loginpath":"D:\\DaoAutoGui\\img\\DaoLogin.png",
               "duserpath":"D:\\DaoAutoGui\\img\\Daologin_user.png",
               "dpwdpath":"D:\\DaoAutoGui\\img\\Daologin_password.png",
               "loginbtnpath":"D:\\DaoAutoGui\\img\\DaoLogin_loginbtn.png",
               "modepath":"D:\\DaoAutoGui\\img\\U8_V10.png",
               "modewinpath":"D:\\DaoAutoGui\\img\\U8_V10_Main.png",
               "hostpath":"D:\\DaoAutoGui\\img\\SQL_HOST.png",
               "sqluserpath":"D:\\DaoAutoGui\\img\\SQL_USER.png",
               "sqlpwdpath": "D:\\DaoAutoGui\\img\\SQL_PWD.png",
               "outputpath": "D:\\DaoAutoGui\\img\\OUTPUT.png",
               "sqltestpath":"D:\\DaoAutoGui\\img\\SQL_TEST.png",
               "sqlconsuccpath":"D:\\DaoAutoGui\\img\\SQL_TEST_SUCCESS.png",
               "okpath":"D:\\DaoAutoGui\\img\\OK.png",
               "connectingpath":"D:\\DaoAutoGui\\img\\CONNECTING.png",
               "reloadpath":"D:\\DaoAutoGui\\img\\Reload.png",
               "reloadyearpath":"D:\\DaoAutoGui\\img\\RELOAD_YEAR.png",
               "sqlnamebtnpath":"D:\\DaoAutoGui\\img\\SQL_BTN.png",
               "sqlconfailpath":"D:\\DaoAutoGui\\img\\SQL_FAILED.png",
               "chasepath":"D:\\DaoAutoGui\\img\\CHASE_DATA.png",
               "chasemenupath":"D:\\DaoAutoGui\\img\\CHASE_MENU.png",
               "chaseallpath":"D:\\DaoAutoGui\\img\\CHASE_ALL_MENU.png",
               "dblchosepath":"D:\\DaoAutoGui\\img\\DBLIST_CHOSE.png",
               "choseallokpath":"D:\\DaoAutoGui\\img\\CHOSEALL_OK.png",
               "choseallpath":"D:\\DaoAutoGui\\img\\CHOSE_ALL.png",
               "sqlserverconpath":"D:\\DaoAutoGui\\img\\U8_V10_SQL_Mode.png",
               "sqlconmenupath":"D:\\DaoAutoGui\\img\\U8_V10_SQLMODE.png",
               "sqlconbtnpath":"D:\\DaoAutoGui\\img\\SQL_CONBTN.png",
               "nonelistpath":"D:\\DaoAutoGui\\img\\DBList_Not_Find.png",
               "chasefinishpath":"D:\\DaoAutoGui\\img\\CHASE_FINISH.png",
               "chasefinish2path": "D:\\DaoAutoGui\\img\\CHASE_FINISH_2.png",
               "chasefinish3path":"D:\\DaoAutoGui\\img\\FINISH_3.png"},
  "Kis": {"iconpath":"D:\\DaoAutoGui\\img\\Daomain.png",
               "mainwinpath":"D:\\DaoAutoGui\\img\\DaoMainWindow.png",
               "loginpath":"D:\\DaoAutoGui\\img\\DaoLogin.png",
               "duserpath":"D:\\DaoAutoGui\\img\\Daologin_user.png",
               "dpwdpath":"D:\\DaoAutoGui\\img\\Daologin_password.png",
               "loginbtnpath":"D:\\DaoAutoGui\\img\\DaoLogin_loginbtn.png",
               "modepath":"D:\\DaoAutoGui\\img\\KIS_PRO_MODE.png",
               "leftpath":"D:\\DaoAutoGui\\img\\LEFT_MENU.png",
               "modewinpath":"D:\\DaoAutoGui\\img\\KIS_MODE_MAIN.png",
               "hostpath":"D:\\DaoAutoGui\\img\\SQL_HOST.png",
               "sqluserpath":"D:\\DaoAutoGui\\img\\SQL_USER.png",
               "sqlpwdpath": "D:\\DaoAutoGui\\img\\SQL_PWD.png",
               "outputpath": "D:\\DaoAutoGui\\img\\OUTPUT.png",
               "sqltestpath":"D:\\DaoAutoGui\\img\\SQL_TEST.png",
               "sqlconsuccpath":"D:\\DaoAutoGui\\img\\SQL_TEST_SUCCESS.png",
               "okpath":"D:\\DaoAutoGui\\img\\OK.png",
               "connectingpath":"D:\\DaoAutoGui\\img\\CONNECTING.png",
               "reloadpath":"D:\\DaoAutoGui\\img\\Reload.png",
               "reloadyearpath":"D:\\DaoAutoGui\\img\\RELOAD_YEAR_KIS.png",
               "sqlnamebtnpath":"D:\\DaoAutoGui\\img\\SQL_BTN.png",
               "sqlconfailpath":"D:\\DaoAutoGui\\img\\SQL_FAILED.png",
               "chasepath":"D:\\DaoAutoGui\\img\\CHASE_DATA.png",
               "chasemenupath":"D:\\DaoAutoGui\\img\\CHASE_MENU.png",
               "chaseallpath":"D:\\DaoAutoGui\\img\\CHASE_ALL_MENU.png",
               "dblchosepath":"D:\\DaoAutoGui\\img\\DBLIST_CHOSE.png",
               "choseallokpath":"D:\\DaoAutoGui\\img\\CHOSEALL_OK.png",
               "choseallpath":"D:\\DaoAutoGui\\img\\CHOSE_ALL.png",
               "sqlserverconpath":"D:\\DaoAutoGui\\img\\U8_V10_SQL_Mode.png",
               "sqlconmenupath":"D:\\DaoAutoGui\\img\\KIS_SQL_MODE_MENU.png",
               "sqlconbtnpath":"D:\\DaoAutoGui\\img\\KIS_SQL_BTN.png",
               "nonelistpath":"D:\\DaoAutoGui\\img\\DBList_Not_Find.png",
               "chasefinishpath":"D:\\DaoAutoGui\\img\\CHASE_FINISH.png",
               "chasefinish2path": "D:\\DaoAutoGui\\img\\CHASE_FINISH_2.png",
                "chasefinish3path":"D:\\DaoAutoGui\\img\\FINISH_3.png"},
  "T+": {"iconpath":"D:\\DaoAutoGui\\img\\Daomain.png",
               "mainwinpath":"D:\\DaoAutoGui\\img\\DaoMainWindow.png",
               "loginpath":"D:\\DaoAutoGui\\img\\DaoLogin.png",
               "duserpath":"D:\\DaoAutoGui\\img\\Daologin_user.png",
               "dpwdpath":"D:\\DaoAutoGui\\img\\Daologin_password.png",
               "loginbtnpath":"D:\\DaoAutoGui\\img\\DaoLogin_loginbtn.png",
               "modepath":"D:\\DaoAutoGui\\img\\U8_Tplus_MODE.png",
               "modewinpath":"D:\\DaoAutoGui\\img\\U8_TPLUS_Main.png",
               "hostpath":"D:\\DaoAutoGui\\img\\SQL_HOST.png",
               "sqluserpath":"D:\\DaoAutoGui\\img\\SQL_USER.png",
               "sqlpwdpath": "D:\\DaoAutoGui\\img\\SQL_PWD.png",
               "outputpath": "D:\\DaoAutoGui\\img\\OUTPUT.png",
               "sqltestpath":"D:\\DaoAutoGui\\img\\SQL_TEST.png",
               "sqlconsuccpath":"D:\\DaoAutoGui\\img\\SQL_TEST_SUCCESS.png",
               "okpath":"D:\\DaoAutoGui\\img\\OK.png",
               "connectingpath":"D:\\DaoAutoGui\\img\\CONNECTING.png",
               "reloadpath":"D:\\DaoAutoGui\\img\\Reload.png",
               "reloadyearpath":"D:\\DaoAutoGui\\img\\RELOAD_YEAR_TPLUS.png",
               "sqlnamebtnpath":"D:\\DaoAutoGui\\img\\SQL_BTN.png",
               "sqlconfailpath":"D:\\DaoAutoGui\\img\\SQL_FAILED.png",
               "chasepath":"D:\\DaoAutoGui\\img\\CHASE_DATA.png",
               "chasemenupath":"D:\\DaoAutoGui\\img\\CHASE_MENU.png",
               "chaseallpath":"D:\\DaoAutoGui\\img\\CHASE_ALL_MENU.png",
               "dblchosepath":"D:\\DaoAutoGui\\img\\DBLIST_CHOSE.png",
               "choseallokpath":"D:\\DaoAutoGui\\img\\CHOSEALL_OK.png",
               "choseallpath":"D:\\DaoAutoGui\\img\\CHOSE_ALL.png",
               "sqlserverconpath":"D:\\DaoAutoGui\\img\\U8_V10_SQL_Mode.png",
               "sqlconmenupath":"D:\\DaoAutoGui\\img\\U8_TPLUS_SQL_MENU.png",
               "sqlconbtnpath":"D:\\DaoAutoGui\\img\\U8_TPLUS_SQL_BTN.png",
               "nonelistpath":"D:\\DaoAutoGui\\img\\DBList_Not_Find.png",
               "chasefinishpath":"D:\\DaoAutoGui\\img\\CHASE_FINISH.png",
               "chasefinish2path": "D:\\DaoAutoGui\\img\\CHASE_FINISH_2.png",
               "chasefinish3path":"D:\\DaoAutoGui\\img\\FINISH_3.png"},
  "Change": {"iconpath":"D:\\DaoAutoGui\\img\\CHANGE_ICON.png",
               "mainwinpath":"D:\\DaoAutoGui\\img\\CHANGE_MAIN.png",
               "loginpath":"D:\\DaoAutoGui\\img\\CHANGE_LOGIN.png",
               "duserpath":"D:\\DaoAutoGui\\img\\CHANGE_USER.png",
               "dpwdpath":"D:\\DaoAutoGui\\img\\CHANGE_PWD.png",
               "loginbtnpath":"D:\\DaoAutoGui\\img\\CHANGE_LOGIN_BTN.png",
               "chosefilepath":"D:\\DaoAutoGui\\img\\CHANGE_FILE.png",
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
               "okcanclepath":"D:\\DaoAutoGui\\img\\OK_CANCLE_BTN.png",
               "noneaugpath":"D:\\DaoAutoGui\\img\\NONE_AUG.png"
    }


}
'''

