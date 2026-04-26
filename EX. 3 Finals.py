def main():
    try:
        username = input("Enter username: ").strip()
        age_input = input("Enter age: ").strip()

        if not username:
            raise ValueError("Username cannot be empty.")

        age = int(age_input) 

        if age <= 0:
            raise ValueError("Age must be a positive number.")

        with open("users.txt", "a") as file:
            file.write(f"{username} - {age}\n")

        print("User saved successfully.\n")

    except ValueError as ve:
        print(f"Input Error: {ve}")

    except Exception as e:
        print(f"Unexpected Error: {e}")

    finally:
        try:
            print("\nSaved Users:")
            with open("users.txt", "r") as file:
                print(file.read())
        except FileNotFoundError:
            print("No users found yet.")
                  
        print("System complete.")
        
main()