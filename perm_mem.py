import json
import uuid

class permMem():
    
    def __init__(self, filepath : str = "tmpFile"):
        self.tmpFile = filepath
        self.error = None
        self.file_open = False
        self.internalData = [] # reference
        
        if(not self._openFile()): raise Exception(f" __init__ : Couldnt open tmp file. Check for tmp availability.{self.error}")
        self.ready = True

    def _openFile(self) -> bool:
        """!!!Opens and cleans the file for startup!!!"""
        try:
            open(self.tmpFile ,"w").write("")   # cleanup tmp 
            self.fileHandler = open(self.tmpFile ,"r+")   # opens in r/w mode as class instance
            self.internalData.append({})
            self.fileHandler.write(str(self.internalData)) # write the start stringified object into file "{}"
            return True
        except Exception as e:
            self.error = f'_openFile:\n{e}'
            sP.log(f'_openFile:\n{e}')
    
    def _loadFile(self) -> object:
        try:
            self.fileHandler.seek(0)
            print(f"tmp file contents :{self.fileHandler.read()}")
            json.loads(self.fileHandler.read())
        except Exception as e:
          print(f'_loadFile: couldnt load from tmp file : {e}')

    def _testJSONability(self, content : str) -> bool:
        """Safety function to prevent illegal input into tmp file"""
        try:
            content = json.loads(content)
            return True
        except Exception as e:
          print(f'_testJSONability: No valid JSON. {e}')
          return False

    def _generalAppend(self, key:str, value: str) -> object:
        if(type(key) is not str or type(value) is not str): raise Exception(f"_generalAppend: wrong input served. takes key:str,value:str, got key:{type(key)} value:{type(value)} ")
        try:
            tmpObj = self._loadFile()
            print("tmpObj: " + str(tmpObj))
            print(f"input of _generalAppend: key/value {key}/{value}")
            return 
            self.internalData.append()
            self.fileHandler.write({str(key):value})
            return True
        except Exception as e:
          print(f'_generalAppend:{e}')
          return False

    def _addsimpleText(self, text) -> int:
        """Writes a simple text into storage and returns an sys unique key"""
        if(text=="" or len(text)<=1): raise Exception("_simpleText: no input provided")
        try:
            self._generalAppend(str(uuid.uuid4().hex),text)
            return True
        except Exception as e:
          print(f'_addsimpleText: {e}')
          raise Exception(f"_addsimpleText: {e}") # pass further the line
        

if __name__ == "__main__":
    pm = permMem()
    pm._addsimpleText("Hi")