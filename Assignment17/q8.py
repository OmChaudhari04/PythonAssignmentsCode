def DisplayPattern(X):
    for i in range(X+1):
        for j in range(1,i+1):
            print(j,end = " ")
        print()
           
                


def main():
    X = int(input("Enter the number : "))

    DisplayPattern(X)

if __name__ == "__main__":
    main()    