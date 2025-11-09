import random

def load_jokes(filename):
    jokes = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if "?" in line:
                    setup, punchline = line.split("?", 1)
                    jokes.append((setup + "?", punchline.strip()))
        return jokes
    except FileNotFoundError:
        print("Error: randomJokes.txt not found.")
        return []

def tell_joke(jokes):
    if not jokes:
        print("No jokes available.")
        return
    setup, punchline = random.choice(jokes)
    print("\nAlexa:", setup)
    input("\nPress ENTER to hear the punchline...")
    print("Alexa:", punchline)

def main():
    jokes = load_jokes("randomJokes.txt")
    print("\nType 'Alexa tell me a joke' to hear one or 'quit' to exit.\n")
    
    while True:
        user_input = input("You: ").strip().lower()
        if user_input == "alexa tell me a joke":
            tell_joke(jokes)
        elif user_input == "quit":
            print("Alexa: Goodbye! Come back for more laughs soon.")
            break
        else:
            print("Alexa: I didn’t understand that. Try again!")

if __name__ == "__main__":
    main()
