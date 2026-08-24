def length(num):
    ret = len(str(num))
    return ret

def main():
    a = int(input("Enter the number: "))
    
    result = length(a)
    print("the length of ",a," is:", result)

if __name__ == "__main__":
    main()        