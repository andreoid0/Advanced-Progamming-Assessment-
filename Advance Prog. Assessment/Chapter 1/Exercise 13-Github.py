def product_of_list(values):
    result = 1
    for v in values:
        result *= v
    return result

numbers = [2, 3, 5, 7]
print("List:", numbers)
print("Product of all elements:", product_of_list(numbers))
