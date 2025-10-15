import configparser

class mainConfig(object):
    def __init__(self,path):
        self.path = path
        self.config= configparser.RawConfigParser()
        self.config.read(self.path,encoding='gbk')
    def Getconfig(self, sect, opt, fallback=None):
        if not self.config.has_section(sect):
            if fallback is not None:
                return fallback
            raise KeyError(f"Section '{sect}' not found in {self.path}")
        if not self.config.has_option(sect, opt):
            if fallback is not None:
                return fallback
            raise KeyError(f"Option '{opt}' not found under '{sect}' in {self.path}")
        return self.config.get(sect, opt)
    def Addconig(self,sect,opt,value):
        if str(sect) not in self.config.sections():
            try:
                self.config.add_section(sect)
                self.config.set(sect,opt,value)
                self.config.write(open(self.path, 'w'))
                return True
            except Exception as e:
                return False
        else:
            try:
                self.config.set(sect,opt, value)
                self.config.write(open(self.path, 'w'))
                return True
            except Exception as e:
                return False
    def Updateconfig(self,sect,opt,value):
        print(sect)
        print(self.config.sections())
        if str(sect) not in self.config.sections():
            try:
                self.config.add_section(sect)
                self.config.set(sect,opt,value)
                self.config.write(open(self.path,'w'))
                return True
            except Exception as e:
                return False
        else:
            print(2)
            try:
                self.config.set(sect,opt, value)
                self.config.write(open(self.path, 'w'))
                return True
            except Exception as e:
                return False
    def Deleteconfig(self,sect,opt):
        if str(sect) in self.config.sections():
            self.config.remove_option(sect,opt)
            self.config.write(open(self.path, 'w'))
    def GetValuelist(self,sect):
        vlist = []
        if str(sect) in self.config.sections():
           for opt in self.config[f'{sect}']:
               vlist.append(self.config[f'{sect}'][f'{opt}'])
           return vlist
    def InitConfig(self,sects,opts,values):
        pass
