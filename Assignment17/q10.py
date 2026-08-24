def Sum(X):
    s=0
    for i in X:
        s=s + int(i)
        
    print(s)       
                


def main():
    X = str(input("Enter the number : "))

    Sum(X)

if __name__ == "__main__":
    main()    