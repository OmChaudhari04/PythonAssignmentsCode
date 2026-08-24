def Cube(num):
    result = num * num * num
    return result

def main():
    a = int(input("Enter the number: "))
    
    result = Cube(a)
    print("Cube is:", result)

if __name__ == "__main__":
    main()
