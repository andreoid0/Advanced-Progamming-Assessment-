count = 0
choice = input("Would you like to continue? (Y/N): ").upper()

while choice == "Y":
    count += 1
    choice = input("Would you like to continue? (Y/N): ").upper()

print("The loop executed", count, "times.")
