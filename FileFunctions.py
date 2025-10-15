import os
import shutil
from os import listdir
from os.path import join, isfile, isdir
import gzip
import zipfile
import re
'''
方法1：导账专用
'''
def initTempDir(path):
    try:
        if isdir(path):
            remove = removefile(path)
            mk = mkdir(path)
            return True
        else:
            return False
    except:
        return False
# 把所有的zip转换到对应的问题号文件夹下面。
def transformChangeZip(daooutpath,realoutpath):
    #先获取倒爷下面的zip文件的信息
    realcreate= mkdir(realoutpath)
    types = 'zip'
    file_list = []
    cg_list = get_file_list(daooutpath, types, file_list)
    if cg_list:
        for cg_zip in cg_list:
            src_file = cg_zip
            filename = getFilename(src_file)
            dct_file = realoutpath +'\\' + filename + '.zip'
            try:
                trans = transformnew(src_file,dct_file)
            except:
                return False
        initdir = initTempDir(daooutpath)
        return True
    else:
        return False
# 清除没有用的aud文件：
def ClearWrongAud_LIST(outputpath):
    types = 'AUD'
    file_list = []
    aud_list = get_file_list(outputpath, types, file_list)
    wrong_list = []
    if aud_list:
        for aud_path in aud_list:
            pattern =r'[-]\d{4}.AUD|[_]\d{4}.AUD'
            res = re.findall(pattern,aud_path)
            if res==[]:
                wrong_list.append(aud_path)
        return wrong_list
def ClearWrongAud(outputpath):
    wronglist = ClearWrongAud_LIST(outputpath)
    if wronglist !=[]:
        for file in wronglist:
            print(file)
            re_wrong = os.remove(file)
#     aud转移
def transformAudfile(outputpath,outbakpath):
    #先获取倒爷下面的zip文件的信息
    realcreate= mkdir(outbakpath)
    types = 'AUD'
    file_list = []
    cg_list = get_file_list(outputpath, types, file_list)
    if cg_list:
        for cg_zip in cg_list:
            src_file = cg_zip
            filename = getFilename(src_file)
            dct_file = outbakpath +'\\' + filename + '.AUD'
            try:
                trans = transformnew(src_file,dct_file)
            except:
                return False
        initdir = initTempDir(outputpath)
        return True
    else:
        return False

# 解压（后面夹的utf_8和cp437是为了避免解压乱码，实际是用rename的方式，去改那个解压出来的乱码名字）
def unzip_file_tplus(zip_src, dst_dir):
    r = zipfile.is_zipfile(zip_src)
    if r:
        print('解压：',zip_src)
        fz = zipfile.ZipFile(zip_src, 'r')
        for file in fz.namelist():
            if file != 'AdditionalXml.xml':
                try:
                    newfile = file.encode('cp437').decode('gbk')
                    fz.extract(file, dst_dir)
                    oldfilename = dst_dir + '\\' + file
                    newfilename = dst_dir + '\\' + newfile+'.bak'
                    try:
                        os.rename(oldfilename, newfilename)
                    except:
                        raise Exception('Rename failed')
                except Exception as e:
                    newfile = file.encode('utf-8').decode('utf-8')
                    fz.extract(file, dst_dir)
                    oldfilename = dst_dir + '\\' + file
                    newfilename = dst_dir + '\\' + newfile + '.bak'
                    try:
                        os.rename(oldfilename, newfilename)
                    except:
                        raise Exception('Rename failed')
    else:
        raise Exception(f'{zip_src} is not zipfile')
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
# 获取特定类型文件的路径
def get_file_list(parent_dir, file_type, file_list):
    """
    :param parent_dir: 想要获取文件列表的一级目录
    :param file_type: 想要获取的文件类型（后缀名）
    :param file_list: 将获取到的文件列表存储到该列表中
    :return: 返回获取到的文件列表
    """
    # 列举出当前文件路径下的所有文件名，也可能是文件夹名
    for f in listdir(parent_dir):
        # 将当前路径下的文件名或文件夹名和上一级目录进行连接，进而获取到一个新的路径
        temp_dir = join(parent_dir, f)
        # 判断当前绝对路径的类型如果是一个文件而非文件夹且文件类型为指定的类型，则将该绝对路径添加到 file_list 文件列表中
        if isfile(temp_dir) and temp_dir.endswith(file_type):
            file_list.append(temp_dir)
        # 如果当前绝对路径的类型是一个文件夹，则递归调用该函数，直到将所有的文件递归获取并判断完毕
        elif isdir(temp_dir):
            get_file_list(temp_dir, file_type, file_list)
    # 返回文件列表 file_list
    return file_list
def gzip_unzip_file(zipfile,dst_file):
    with gzip.open(f'{zipfile}', 'rb') as f_in:
        with open(f'{dst_file}', 'wb') as f_out:
            shutil.copyfileobj(f_in, f_out)
def ZipThisFile(zipfile):
    zip_src = zipfile
    file_name = zipfile.split('\\')[-1]
    # print('file_name',file_name)
    dst_src = zipfile.split(file_name)[0] + str(file_name).replace('.zip','.bak')
    # print('dst_src',dst_src)
    try:
        gzip_unzip_file(zip_src,dst_src)
        return dst_src
    except Exception as e:
        print('解压错误:')
        print(e)
        return False

# 更改文件名字
def BaktoZip(filepath):
    res = os.path.exists(filepath)
    if res:
        filepath = repath(filepath)
        if filepath != '':
            filewhole = filepath.split('\\')[-1]
            filename = filewhole.split('.')[0]
            newfilename =  filename +'.'+'zip'
            newfilepath = filepath.replace(filewhole,newfilename)
            try:
                shutil.copy(filepath, newfilepath)
                return newfilepath
            except:
                return False
# 获取当前文件夹下面的文件夹路径
def get_list_dir(rootDir):
    dir_list = []
    dir_path = rootDir
    file_ls = os.listdir(dir_path)  # 获取所有文件名称
    for file in file_ls:
        file_name = rootDir+'\\'+file
        if os.path.isdir(file_name):
            dir_list.append(file_name)
    return dir_list

# T3模式改BA_为zip
def T3Data_to_bak(parentfile):
    types = 'BA_'
    file_list = []
    ba_list = get_file_list(parentfile, types, file_list)
    if ba_list:
        ba_zip_list = []
        zip_ok_list = []
        for file in ba_list:
            ba_zip = BaktoZip(file)
            # print('ba_zip',ba_zip)
            if ba_zip:
                ba_zip_list.append(ba_zip)
        for ba_zip_file in ba_zip_list:
            zip_file = ZipThisFile(ba_zip_file)
            if zip_file:
                zip_ok_list.append(zip_file)
        return zip_ok_list
    else:
        print('路径下没有BA_文件')
        bak_list = U6Data_bak_list(parentfile)
        if bak_list:
            return bak_list
        else:
            print('pass')
# 所有模式公用的bak获取方式
def Data_to_bak(parentfile):
    types = 'BA_'
    file_list = []
    ba_list = get_file_list(parentfile, types, file_list)
    if ba_list:
        ba_zip_list = []
        zip_ok_list = []
        for file in ba_list:
            ba_zip = BaktoZip(file)
            # print('ba_zip',ba_zip)
            if ba_zip:
                ba_zip_list.append(ba_zip)
        for ba_zip_file in ba_zip_list:
            zip_file = ZipThisFile(ba_zip_file)
            if zip_file:
                zip_ok_list.append(zip_file)
        return zip_ok_list
    else:
        print('路径下没有BA_文件')
        bak_list = U6Data_bak_list(parentfile)
        if bak_list:
            return bak_list
        else:
            print('路径下没有BAK文件')
            bak_list = KisData_bak_list(parentfile)
            if bak_list:
                return bak_list
            else:
                print('路径下没有bak文件')
                bak_list = Tplus_zip_to_bak(parentfile)
                if bak_list:
                    print('bak_list-----bak',bak_list)
                    return bak_list
                else:
                    return []
                    print('路径下没有zip文件')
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

# T3模式下万一是U6形式的数据：
def U6Data_bak_list(parentfile):
    types = 'BAK'
    file_list = []
    bak_list = get_file_list(parentfile, types, file_list)
    if bak_list:
        return bak_list
    else:
        print('路径下没有BAK文件')

def KisData_bak_list(parentfile):
    types = 'bak'
    file_list = []
    bak_list = get_file_list(parentfile, types, file_list)
    if bak_list:
        print('就到这里了',bak_list)
        return bak_list
    else:
        print('路径下没有bak文件')
def Tplus_get_bak(parentfile):
    types = 'zip'
    file_list = []
    zip_list = get_file_list(parentfile, types, file_list)
    xml_name = ['AdditionalXml.xml']
    if zip_list:
        zip_ok = []
        zip_wrong= []
        for zipfile in zip_list:
            try:
                zipnamelist = getzipfilename(zipfile)
                tplusbakname = list(set(zipnamelist)-set(xml_name))[0]
                print('tplusbakname',tplusbakname)
                print('zipnamelist',zipnamelist)
                zip_ok.append([zipfile,tplusbakname])
            except:
                zip_wrong.append(zipfile)
        print('zipok',zip_ok)
        return [zip_ok,zip_wrong]
def Tplus_zip_to_bak(parentfile):
    if parentfile != None:
        zip_ok_list = Tplus_get_bak(parentfile)[0]
        bak_list = []
        wrong_list = []
        for zip in zip_ok_list:
            try:
                zipdir = getparentpath(zip[0])
                print('zipdir',zipdir)
                unzip_file_tplus(zip[0],zipdir)
                bakname = zipdir+'\\' + zip[1] +'.bak'
                bak_list.append(bakname)
            except:
                wrong_list.append(zip)
        return bak_list
    else:
        return []



'''
判断文件是否存在
'''
# mkdir基础版本，用来确认是否存在对应文件用的
def ExistFile(path,filename,type):
    path = repath(path)
    file = path +'\\'+filename+'.'+type
    res = os.path.exists(file)
    if not res:
        return False
    else:
        return True
#  检验zip包是否都存在用的
def Existfiles(file):
    res = os.path.exists(file)
    if not res:
        return False
    else:
        return True
# 判断是否有对应文件夹用的
def ExistFloader(path):
    path = repath(path)
    folder =  os.path.exists(path)
    if not folder:
        return False
    else:
        return True
'''
变更名字
'''
def repath(path):
    newpath = path.replace('/','\\')
    return newpath

'''
获取信息
'''
# 从路径中剥离文件名字用的
def getFilename(filepath):
    filepath = repath(filepath)
    if filepath != '':
        filewhole = filepath.split('\\')[-1]
        filename = filewhole.split('.')[0]
        return filename
    else:
        return False
def getFilePathList(path, filetype):
    pathList = []
    path = repath(path)
    for root, dirs, files in os.walk(path):
        for file in files:
            if file.endswith(filetype):
                pathList.append(os.path.join(root, file))
    return pathList  # 输出以filetype为后缀的列表
# 获取上级目录用的
def getparentpath(path):
    parent_path = os.path.dirname(path)
    return parent_path
## 从路径中剥离文件带后缀的名字用
def getRealFilename(filepath):
    filepath = repath(filepath)
    if filepath != '':
        filewhole = filepath.split('\\')[-1]
        return filewhole
    else:
        return False
# 根据文件路径值去除类型后缀，得到文件名字
'''
对文件操作
'''
# 创建文件路径（没有就创建）
def mkdir(path):
    path = repath(path)
    folder = os.path.exists(path)
    if not folder:  # 判断是否存在文件夹如果不存在则创建为文件夹
        try:
            os.makedirs(path)  # makedirs 创建文件时如果路径不存在会创建这个路径
            # print("---  目录生成中...  ---")
            # print("---  OK  ---")
            return 'Create file Success'
        except Exception as e:
            # print('非法的目录名')
            return 'Invalid FileName'
    else:
        # print(f"---  {path}目录已存在！  ---")
        return 'Exists'
# 移动文件
def transform(path1,filename1,path2,filename2):
    path1 = repath(path1)
    path2 = repath(path2)
    filepath1 = path1+'\\'+filename1
    filepath2 = path2+'\\'+filename2
    try:
        shutil.move(filepath1, filepath2)
        return True
    except Exception as e:
        return False
def transformnew(file1,file2):
    try:
        shutil.move(file1, file2)
        return True
    except Exception as e:
        print(e)
        return False
# 删除文件用的
def removefile(path):
    try:
        shutil.rmtree(path)
        return True
    except Exception as e:
        return False
# 删除文件夹下文件
def del_file(path_data):
    path_data = repath(path_data)
    for i in os.listdir(path_data) :# os.listdir(path_data)#返回一个列表，里面是当前目录下面的所有东西的相对路径
        file_data = path_data + "\\" + i#当前文件夹的下面的所有东西的绝对路径
        if os.path.isfile(file_data) == True:#os.path.isfile判断是否为文件,如果是文件,就删除.如果是文件夹.递归给del_file.
            os.remove(file_data)
        else:
            del_file(file_data)
# 更改文件名字
def Bakrenamefile(filepath):
    res = os.path.exists(filepath)
    if res:
        filepath = repath(filepath)
        if filepath != '':
            filewhole = filepath.split('\\')[-1]
            filename = filewhole.split('.')[0]
            newfilename =  filename +'_bak'+'.'+filewhole.split('.')[-1]
            newfilepath = filepath.replace(filewhole,newfilename)
            try:
                os.rename(filepath,newfilepath)
                return newfilepath
            except:
                return False
# 重命名文件用的，实际没用到这个函数
def renamefile(filepath,newfilepath):
    res = os.path.exists(filepath)
    if res:
        try:
            os.rename(filepath, newfilepath)
        except:
            return False
# DBmode下的移动
def DBtransform(filepath1,filepath2):
    try:
        shutil.move(filepath1, filepath2)
        return True
    except Exception as e:
        return False

# if __name__ == '__main__':
#     parentdir = 'D:\自动化处理导账\用友\HKJ-555704'
#     types = 'BA_'
#     src = r'D:\自动化处理导账\T+\YDZCW-553171\2内蒙古鼎增咨询服务有限责任公司20230901115147.zip'
#     dst = 'D:\自动化处理导账\T+\HKJ-550901'
#     dir  =getparentpath(src)
#     b = unzip_file_tplus(src,dst)
#     print(dir)