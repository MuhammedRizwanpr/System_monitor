import os
import platform
import subprocess
from os import remove


def system_info():
    print(f"System OS : {platform.system()}")
    print(f"System version : {platform.release()}")
    print(f"System Processor : {platform.processor()}")
def file_opration(*arg):
    if len(arg)==2 and arg[1] !="remove":
        newname,oldname=arg
        os.rename(newname,oldname)
    elif len(arg)==1:
        filename=arg[0]
        with open(filename,"x") as f:
            f.write("hello")
    elif len(arg)==0:
        print(os.getcwd())
    elif len(arg)==2 and arg[1]=="remove":
        delname=arg[0]
        os.remove(delname)
def network_info():
    subprocess.run("ipconfig")

def list_porcesses():
    os.system("tasklist")
num=1
while num:
    print("     System monitor tool")
    print("______________________________")
    print("1.System information ")
    print("2.File operation ")
    print("3.Network information ")
    print("4.Lists live processes")

    choice=input(" enter you choice : ")

    if choice=="1":
        system_info()
    elif choice=="2":
        value=input("1.create\n2.rename\n3.delete\n : ")
        if value=="1":
            newname=input("enter new name for file : ")
            file_opration(newname)
            print("Created new file..")
        elif value=="2":
            oldfile=input("enter old file name : ")
            newfile=input("enter new file name : ")
            file_opration(oldfile, newfile)
            print("Rename completed..")
        elif value=="3":
            delname=input("enter filename to delete : ")
            file_opration(delname, "remove")
            print("file is deleted..")
    elif choice=="3":
        network_info()
    elif choice=="4":
        list_porcesses()
    else:
        print("Invalid choice..!")
    result=input("need to continue enter yes other wise  no : ")
    result=result.lower()
    if result=="no":
        print("thank you for using...")
        num=0
    else:
        num=1