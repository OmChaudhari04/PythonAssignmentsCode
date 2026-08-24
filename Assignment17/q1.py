from Arithmetic import Add,Sub,Div,Mul

def main():
    X = int(input("Enter the first number : "))
    Y = int(input("Enter the second number : "))

    addition = Add(X,Y)
    Substraction = Sub(X,Y)
    Multiplication = Mul(X,Y)
    Division = Div(X,Y)

    print("Addition : ",addition)
    print("Substraction : ",Substraction)
    print("Multiplication : ",Multiplication)
    print("Division : ",Division)

if __name__ == "__main__":
    main()