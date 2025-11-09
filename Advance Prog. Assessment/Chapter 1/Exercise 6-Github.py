for number in range(1, 101):
    text = ""
    if number % 3 == 0:
        text += "Fizz"
    if number % 5 == 0:
        text += "Buzz"
    print(text if text else number)
