def Factors(X):
    ret = []
    for i in range(1,X+1):
        if (X%i == 0):
            ret.append(i)

    return ret        
    

def main():
    X = int(input("Enter the number : "))

    Result = Factors(X)

    print(f"The factors of {X} are {Result}")
if __name__ == "__main__":
    main()    