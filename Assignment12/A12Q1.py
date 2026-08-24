def Vovel(x):
    V = "aeiou"

    for i in V:
        if x == i:
            result = "Vovel"
            break
        else:
            result = "Consonant"

    return result        


def main():
    x = input("Enter the Alphabet : ")

    ret = Vovel(x)

    print("The Alphabet ",x," is : ",ret)

if __name__ == "__main__":
    main()    