def Sum(num):
    Total = 0
    for i in range(1, num+1):
        Total = Total + i
    return Total    

def main():
    a = int(input("Enter the number: "))
    result = Sum(a)
    print("the Sum of numbers from 1 to ",a," is:", result)


if __name__ == "__main__":
    main()
