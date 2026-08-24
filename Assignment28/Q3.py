def main():
    try:
        fobj = open("Demo.txt","r")

        for line in fobj:

            print(line, end= "")



    except FileNotFoundError as fobj:
        print("File is not present in current directory")

if __name__ == "__main__":
    main()            