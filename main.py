# Question 3: Main Program using User Defined Module

import mymath

while True:
    print("\n================================")
    print("       MY MATH PROGRAM")
    print("================================")
    print("1. Find Factorial")
    print("2. Check Prime Number")
    print("3. Reverse a Number")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        num = int(input("Enter a number: "))
        print("Factorial:", mymath.factorial(num))

    elif choice == "2":
        num = int(input("Enter a number: "))

        if mymath.is_prime(num):
            print(num, "is a Prime Number")
        else:
            print(num, "is not a Prime Number")

    elif choice == "3":
        num = int(input("Enter a number: "))
        print("Reversed Number:", mymath.reverse_number(num))

    elif choice == "4":
        print("Thank you! Program completed.")
        break

    else:
        print("Invalid choice! Please try again.")