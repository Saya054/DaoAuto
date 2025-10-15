import json
from FileFunctions import repath

def Getjsondata(key,path):
    try:
        with open(repath(path),'r',encoding='utf-8') as f:
            key_values = json.load(f)
        if key in key_values:
            value = key_values[key]
            return value
        else:
            return None
    except Exception as e:
        print(e)
        return False

def GetJsonAlldata(path):
    try:
        with open(repath(path), 'r', encoding='utf-8') as f:
            content = f.read()
            data = json.loads(content)
        return data
    except Exception as e:
        print(e)
        return False


