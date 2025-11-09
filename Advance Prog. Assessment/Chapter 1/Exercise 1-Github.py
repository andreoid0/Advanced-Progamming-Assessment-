name = input("Enter your name: ")
age = int(input("Enter your age: "))

formatted_name = name.title()
age_next_year = age + 1
name_length = len(formatted_name)

print("\n--- User Details ---")
print("Name:", formatted_name)
print("Age:", age)
print("Length of your name:", name_length)
print("Your age after one year will be:", age_next_year)
