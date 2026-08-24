def main():
    try: 
        fobj = open("Demo.txt","r")

        lines = len(fobj.readlines())

        print("Number of lines :", lines)

    except FileNotFoundError as fobj:
        print("File is not present in current directory")     


if __name__ == "__main__":
    main()        