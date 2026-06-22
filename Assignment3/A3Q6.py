import sys
def main():
    val1 = int(input("Enter the value : "))
    print("The data type of the value is :", type(val1))
    print("The memory address of the value is :", id (val1))
    print("Size in bytes of the variable entered by user is : ", sys.getsizeof(val1))
    pass
if __name__ == "__main__":
    main()