def Reverse(num):
    ret = ""
    for no in str(num):
        ret = no + ret
    return ret

def main():
    a = int(input("Enter the number: "))
    print("the Reverse of ",a," is:")
    print(Reverse(a))

if __name__ == "__main__":
    main()        