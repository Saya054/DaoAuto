import os
import win32security
import ntsecuritycon
from Configagent import mainConfig
from FileFunctions import  get_file_list,Existfiles
from initData import initConfig
# 创建访问控制列表
def create_acl():
    acl = win32security.ACL()
    return acl

# 添加访问控制项
def add_access_control_entry(acl, sid, permissions):
    acl.AddAccessAllowedAce(ntsecuritycon.FILE_ALL_ACCESS, sid)

# 设置安全描述符的访问控制列表
def set_security_descriptor_dacl(path, acl):
    sd = win32security.GetFileSecurity(path, win32security.DACL_SECURITY_INFORMATION)
    sd.SetSecurityDescriptorDacl(1, acl, 0)
    win32security.SetFileSecurity(path, win32security.DACL_SECURITY_INFORMATION, sd)

# 获取文件或目录的安全描述符
def get_security_descriptor(path):
    return win32security.GetFileSecurity(path, win32security.DACL_SECURITY_INFORMATION)

# 设置文件的权限
def set_file_permissions(file_path, user):
    acl = create_acl()
    sid = win32security.LookupAccountName(None, user)[0]
    add_access_control_entry(acl, sid, ntsecuritycon.FILE_ALL_ACCESS)
    set_security_descriptor_dacl(file_path, acl)

def initeveryone():
    basedir = os.getcwd()
    configdir = basedir + '\\' + 'config.ini'
    if not Existfiles(configdir):
        with open(configdir, "w", encoding='gbk') as f:
            f.write(initConfig)
def changeEveryone():
    basedir = os.getcwd()
    configdir = basedir + '\\' + 'config.ini'
    parentfile = mainConfig(configdir).Getconfig('FileConfig','changepath')
    file_list = []
    file_type = 'zip'
    zip_list = get_file_list(parentfile,file_type,file_list)
    success_list = []
    fail_list = []
    if zip_list!= []:
        for zip_file in zip_list:
            try:
                user = "Everyone"
                set_file_permissions(zip_file, user)
                print(f'{zip_file}修改权限成功')
                success_list.append(zip_file)
            except Exception as e:
                print(f'{zip_file}修改权限错误：{e}')
                fail_list.append(zip_file)
        print(f'{parentfile}权限修改完毕')
        if fail_list==[]:
            return [True,'Allcomplete']
        elif success_list:
            return [False,'Allfailed']
        else:
            return [False,fail_list]
    else:
        return [False,'Allfailed']

# if __name__ =='__main__':
#     print('----开始转换权限----')
#     changeEveryone()
#     print('----转换结束----')
