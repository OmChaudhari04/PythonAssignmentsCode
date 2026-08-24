def nums(x):
    
    r = []
    for i in range(x , 0,-1):
        r.append(i)
        

    print("The numbers are :",*r)    


def main():
    X = int(input("Enter the number :"))

    nums(X)

if __name__ == "__main__":
    main()    