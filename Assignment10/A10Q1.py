def Sum(num):
    for i in range(1,11):
        print(num*i, end=" ")

def main():
    a = int(input("Enter the number: "))
    print("the Multiplication table of ",a," is:")

    result = Sum(a)

if __name__ == "__main__":
    main()
