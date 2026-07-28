import sys
class safePrint():
    def __init__(self):
        pass
    
    def log(self,message):
        if(type(message) is not str): return "Invalid log format. Only pass strings."
        print(message, file=sys.stderr)

