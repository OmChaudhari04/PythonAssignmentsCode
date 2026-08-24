def display(x):
    if (x > 0):
        print("Positive Number") 
    elif (x<0):
        print("Negative number")
    else:
        print("Zero")        

def main():
    x = int(input("Enter the number : "))
    display(x)

if __name__ == "__main__":
    main()            
