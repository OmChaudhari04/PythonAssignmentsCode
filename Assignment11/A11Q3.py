def SumOfDigits(num):
    result = 0
    for no in str(num):
        result += int(no)
    return result    

def main():
    a = int(input("Enter the number: "))
    
    result = SumOfDigits(a)
    print("the Sum of digits of ",a," is:", result)

if __name__ == "__main__":
    main()        