import os
import time 
import schedule

def DirectoryInfo(Directory):
    SubFolderCounter = 0
    FileCounter = 0
    for FolderName, SubFolder, FileName in os.walk(Directory):
        #print(FolderName)
        for Sfolder in SubFolder:
            SubFolderCounter += 1 
            print(Sfolder)
        for fname in FileName:
            FileCounter += 1    

    print("Directory Scanned: ",Directory)
    print("Total files : ",FileCounter)
    print("Total Subdirectories : ",SubFolderCounter)         
        


def main():
    Directory = input("Enter the directory name : ")

    DirectoryInfo(Directory)


if __name__ == "__main__":
    main()