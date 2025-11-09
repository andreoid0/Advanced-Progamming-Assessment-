locations = ['dubai', 'paris', 'switzerland', 'London', 'amsterdam', 'New York']

print("Original list:", locations)
print("Length of list:", len(locations))

print("\nAlphabetical order (using sorted):", sorted(locations))
print("Original order remains:", locations)

print("\nReverse alphabetical order (using sorted):", sorted(locations, reverse=True))
print("Original order remains:", locations)

locations.reverse()
print("\nAfter using reverse():", locations)

locations.sort()
print("After using sort() alphabetically:", locations)

locations.sort(reverse=True)
print("After using sort() in reverse alphabetical order:", locations)
