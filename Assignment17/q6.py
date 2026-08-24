def DisplayPattern(X):
    for i in range(X,0,-1):
        for j in range(i):
            print("*",end = " ")
        print()
           
                


def main():
    X = int(input("Enter the number : "))

    DisplayPattern(X)

if __name__ == "__main__":
    main()    