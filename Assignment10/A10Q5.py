def Odd(num):
    
    for i in range(1, num+1):
        if i % 2 != 0:
            print(i, end=" ")  


def main():
    a = int(input("Enter the number: "))
    print("the Odd numbers from 1 to ",a," are:")
    Odd(a)

if __name__ == "__main__":
    main()
