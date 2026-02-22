import random
import string

def generate_password(length):
    # Combine lowercase, uppercase, digits, and symbols
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Randomly pick characters from the list
    password = ''.join(random.choice(characters) for i in range(length))
    
    return password

def main():
    print("--- 🛡️ SafePass Generator ---")
    
    try:
        user_length = int(input("Enter password length (e.g., 12): "))
        if user_length < 4:
            print("Password should be at least 4 characters!")
        else:
            new_password = generate_password(user_length)
            print(f"\nYour Secure Password: {new_password}")
            print("Keep it safe!\n")
    except ValueError:
        print("Please enter a valid number.")

if __name__ == "__main__":
    main()