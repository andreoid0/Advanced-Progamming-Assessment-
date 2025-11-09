marks = [
    ("CodeLab I", 67),
    ("web Development", 75),
    ("CodeLabII", 74),
    ("Smartphone Apps", 68),
    ("Games Development", 70),
    ("Responsive web", 65)
]

print("Original list:")
print(marks)

ascending = sorted(marks, key=lambda x: x[1])
print("\nSorted by marks (low to high):")
print(ascending)

descending = sorted(marks, key=lambda x: x[1], reverse=True)
print("\nSorted by marks (high to low):")
print(descending)
