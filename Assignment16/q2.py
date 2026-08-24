def ChkNum(x):
    if (x%2 == 0) :
        print("Even Number")
    else:
        print("Odd number")


def main():
    num = int(input("Enter the number : "))
    ChkNum(num)

if __name__ == "__main__":
    main()
