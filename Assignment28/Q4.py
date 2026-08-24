def main ():
    try: 
        fobj = open("Demo.txt","r")

        aobj = open("ABC.txt","w")

        for line in fobj:

            aobj.write(line)



    except FileNotFoundError as fobj:
        print("File is not present in current directory")    



if __name__ == "__main__":
    main()    