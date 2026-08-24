def Factorial(num):
    Total = 1
    for i in range(1, num+1):
        Total = Total * i
    return Total    

def main():
    a = int(input("Enter the number: "))
    result = Factorial(a)
    print("the Factorial of ",a," is:", result)

if __name__ == "__main__":
    main()
