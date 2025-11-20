import os

def get_system_info():
    
    print(os.name)

    
    if os.name == "posix":
        info = os.uname()  
        print("Tizim nomi:", info.sysname)
        print("Apparat identifikatori:", info.machine)
