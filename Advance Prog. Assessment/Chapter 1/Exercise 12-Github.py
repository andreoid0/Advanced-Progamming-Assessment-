import math

def area_square():
    side = float(input("Enter the length of a side: "))
    print("Area of Square:", side * side)

def area_circle():
    radius = float(input("Enter the radius: "))
    print("Area of Circle:", math.pi * radius * radius)

def area_triangle():
    base = float(input("Enter the base: "))
    height = float(input("Enter the height: "))
    print("Area of Triangle:", 0.5 * base * height)

print("1: Area of Square")
print("2: Area of Circle")
print("3: Area of Triangle")

choice = input("Enter your choice (1-3): ")

if choice == "1":
    area_square()
elif choice == "2":
    area_circle()
elif choice == "3":
    area_triangle()
else:
    print("Invalid choice!")
