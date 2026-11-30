from activity23_1 import *

print("WELCOME TO THE PYTHON MENU SYSTEM")
visitor = input("Hello! May I know your name? ---> ")

print(f"Welcome {visitor}! Choose an option:")
print("A - Display Greeting\nB - Calculate Factorial\nC - Draw Triangle\nD - Close Program")

running = True

while running:
    option = input("Enter your choice (A-D) ---> ").lower()

    if option == 'a':
        user_name = input("Enter your complete name ---> ")
        GreetWithName(user_name)
        continue

    elif option == 'b':
        value = int(input("Enter a number ---> "))
        print(f"The factorial of {value} is {Factorial(value)}")
        continue

    elif option == 'c':
        print("Generating the triangle pattern...")
        code_challenge11()
        continue

    elif option == 'd':
        print("Thank you for using the program. Goodbye!")
        break

    else:
        print("Invalid choice. Program will now close.")
        break
