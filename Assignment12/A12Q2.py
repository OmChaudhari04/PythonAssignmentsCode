def Factor(no):
    ans = list()

    for i in range(1,no+1):
        if (no%i == 0):
            ans.append(i)
    
    return ans        


def main():
    x =  int(input("Enter the number :"))

    ret =  Factor(x)

    print("The factors of the number ",x," are : ",*ret)

if __name__ == "__main__":
    main()