import schedule
import shutil
import time
import os
import sys
def CopyFile(Sfile,Dpath):
    SourcePath = os.path.join(,Sfile)

    print(SourcePath)

    FileName = time.strftime("Data_%d_%m_%y_%H_%M_%S.txt")
    File = os.path.join(Dpath,FileName)
    print(File)
    shutil.copy(Sfile,File)




def main():
    Sourcefile = sys.argv[1]
    DestinationPath = sys.argv[2]

    CopyFile(Sourcefile,DestinationPath)


if __name__ == "__main__":
    main()