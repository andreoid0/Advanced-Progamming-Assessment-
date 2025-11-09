a = float(input("Enter the length of side A: "))
b = float(input("Enter the length of side B: "))
c = float(input("Enter the length of side C: "))

if (a + b > c) and (a + c > b) and (b + c > a):
    print("\nIt forms a valid triangle.")

    if a == b == c:
        print("Type of triangle: Equilateral")
    elif a == b or a == c or b == c:
        print("Type of triangle: Isosceles")
    else:
        print("Type of triangle: Scalene")
else:
    print("\nThe given sides do not form a valid triangle.")
