def Factorial(X):
    sum = 1
    for i in range(1,X+1):
        sum = sum*i
                
    return sum

def main():
    X = int(input("Enter the number : "))

    Result = Factorial(X)

    print(f"The factorial of {X} is {Result}")
if __name__ == "__main__":
    main()    