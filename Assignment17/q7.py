def DisplayPattern(X):
    for i in range(X):
        for j in range(1,X+1):
            print(j,end = " ")
        print()
           
                


def main():
    X = int(input("Enter the number : "))

    DisplayPattern(X)

if __name__ == "__main__":
    main()    