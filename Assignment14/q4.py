mini = lambda x,y:min(x,y)




def main():
    X = int(input("Enter the 1st number : "))
    Y = int(input("Enter the 2nd number : "))
    print(f"The minimum number between {X} and {Y} is {mini(X,Y)}")
if __name__ == "__main__":
    main()    