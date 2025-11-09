numbers = [12, 45, 7, 23, 56, 89, 34, 2, 78, 10]

print("List elements:")
for n in numbers:
    print(n, end=" ")

print("\nHighest value:", max(numbers))
print("Lowest value:", min(numbers))

numbers.sort()
print("Ascending order:", numbers)

numbers.sort(reverse=True)
print("Descending order:", numbers)

numbers.append(99)
numbers.append(15)
print("List after appending:", numbers)
