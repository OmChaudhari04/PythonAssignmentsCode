def add(x,y):
    r = x+y
    print("Addition :",r)

def sub(x,y):
    r = x-y
    print("Substraction :",r)    

def mul(x,y):
    r = x*y
    print("Multiplication :",r)

def div(x,y):
    r = x/y
    print("Division :",r)

def main():
    X = int(input("Enter the first number : "))

    Y = int(input("Enter the second number : "))

    add(X,Y)
    sub(X,Y)
    mul(X,Y)
    div(X,Y)


if __name__ == "__main__":
    main()    