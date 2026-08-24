def ChkPrime(num):
    if num <= 1:
        return False
        
    for i in range(2, int(num / 2) + 1):
        if num % i == 0:
            return False
            
    return True

def main():
    print("Input : ", end="")
    X = int(input())

    bRet = ChkPrime(X)

    print("Output : ", end="")
    if bRet == True:
        print("It is Prime Number")
    else:
        print("It is not a Prime Number")

if __name__ == "__main__":
    main()