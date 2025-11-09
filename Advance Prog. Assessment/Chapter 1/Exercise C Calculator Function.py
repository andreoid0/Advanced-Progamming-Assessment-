def calculator():
    while True:
        print("\nSimple Calculator")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Modulus")

        choice = input("Enter your choice (1-5): ")

        if choice in ('1', '2', '3', '4', '5'):
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == '1':
                print("Result:", num1 + num2)
            elif choice == '2':
                print("Result:", num1 - num2)
            elif choice == '3':
                print("Result:", num1 * num2)
            elif choice == '4':
                if num2 != 0:
                    print("Result:", num1 / num2)
                else:
                    print("Error: Division by zero!")
            elif choice == '5':
                print("Result:", num1 % num2)
        else:
            print("Invalid option!")

        again = input("Do you want another calculation? (Y/N): ").upper()
        if again != "Y":
            print("Goodbye!")
            break

calculator()
