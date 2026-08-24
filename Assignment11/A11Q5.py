def is_palindrome(num_str):
    return num_str == num_str[::-1]

def main():
    user_input = input("Enter the number: ")
    
    if is_palindrome(user_input):
        print(f"{user_input} is a palindrome.")
    else:
        print(f"{user_input} is not a palindrome.")

if __name__ == "__main__":
    main()