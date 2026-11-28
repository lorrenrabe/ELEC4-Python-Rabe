# Name: Lorren D. Rabe
# Section: IV-BSIT A
# Activity: P4 - Safe Menu Program
# Date: November 21, 2026

def divide_numbers():
    print("\n===== DIVISION =====")

    try:
        first_number = float(input("Enter the first number: "))
        second_number = float(input("Enter the second number: "))

        result = first_number / second_number

    except ValueError:
        print("Error: Please enter valid numeric values.")

    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")

    else:
        print(f"Result: {result}")

    finally:
        print("Division operation finished.")


def open_text_file():
    print("\n===== OPEN TEXT FILE =====")
    file_name = input("Enter the file name: ").strip()

    try:
        with open(file_name, "r", encoding="utf-8") as file:
            contents = file.read()

    except FileNotFoundError:
        print(f"Error: The file '{file_name}' does not exist.")

    except PermissionError:
        print("Error: You do not have permission to open this file.")

    except OSError as error:
        print(f"File error: {error}")

    else:
        print("\nFile contents:")
        print(contents if contents else "(The file is empty.)")

    finally:
        print("File operation finished.")


def main():
    while True:
        print("\n========== SAFE MENU PROGRAM ==========")
        print("1. Divide Two Numbers")
        print("2. Open a Text File")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            divide_numbers()

        elif choice == "2":
            open_text_file()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid menu selection. Choose 1, 2, or 3.")


if __name__ == "__main__":
    main()



