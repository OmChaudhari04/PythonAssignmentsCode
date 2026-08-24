def ChkGreater(num1, num2):
    if num1 > num2:
        return num1
    else:
        return num2

def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = ChkGreater(a, b)
    print("Greater number is:", result)

if __name__ == "__main__":
    main()
