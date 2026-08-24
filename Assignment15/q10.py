
def main():
    nums = []
    X = int(input("Enter the number of entries you want to enter : "))
    print("Enter the entries : ")
    for i in range(0,X):
        nums.append(int(input()))  
    squares = list(filter (lambda x: x if x%2 == 0 else None, nums) )
    print(len(squares))   

if __name__ == "__main__":
    main()