from functools import reduce
def main():
    nums = []
    X = int(input("Enter the number of entries you want to enter : "))
    print("Enter the entries : ")
    for i in range(0,X):
        nums.append(int(input()))  
    squares = reduce (lambda x,y : x if x<y else y , nums) 
    print(squares)   

if __name__ == "__main__":
    main()