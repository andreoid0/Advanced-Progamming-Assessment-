rows = 5
print("Star Pattern:\n")

for row in range(rows):
    for col in range(row + 1):
        print("*", end=" ")
    print()
