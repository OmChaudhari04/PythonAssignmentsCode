def Prime(num):
    primes = []
    for i in range(2, num + 1):
        prime = True
        for j in range(2,i):
            if i % j == 0:
                prime = False
                break
        if prime == True:
            primes.append(i)
    return primes 



def main():
    a = int(input("Enter the number: "))
    
    result = Prime(a)
    print("Prime numbers from 1 to ",a," are:", result)

if __name__ == "__main__":
    main()