import random
import time

def displayMenu():
    print("========== MATHS QUIZ ==========")
    print("Select Difficulty Level:")
    print("1. Easy (1-digit numbers)")
    print("2. Moderate (2-digit numbers)")
    print("3. Advanced (4-digit numbers)")
    print("===============================")
    while True:
        try:
            choice = int(input("Enter your choice (1-3): "))
            if choice in [1, 2, 3]:
                return choice
            else:
                print("Please choose 1, 2, or 3.")
        except ValueError:
            print("Invalid input. Enter a number (1-3).")

def randoming(level):
    if level == 1:
        return random.randint(1, 9), random.randint(1, 9)
    elif level == 2:
        return random.randint(10, 99), random.randint(10, 99)
    else:
        return random.randint(1000, 9999), random.randint(1000, 9999)

def decideOperation():
    return random.choice(['+', '-'])

def displayProblem(num1, num2, operation):
    print(f"\nWhat is {num1} {operation} {num2}?")
    start_time = time.time()
    while True:
        try:
            answer = int(input("Your answer: "))
            end_time = time.time()
            time_taken = round(end_time - start_time, 2)
            return answer, time_taken
        except ValueError:
            print("Please enter a valid number.")

def isCorrect(num1, num2, operation, userAnswer):
    correctAnswer = num1 + num2 if operation == '+' else num1 - num2
    return userAnswer == correctAnswer, correctAnswer

def provideHint(num1, num2, operation, correctAnswer):
    if operation == '+':
        print(f"💡 Hint: You're adding {num1} and {num2}. The answer is between {correctAnswer - 10} and {correctAnswer + 10}.")
    else:
        print(f"💡 Hint: You're subtracting {num2} from {num1}. The answer is between {correctAnswer - 10} and {correctAnswer + 10}.")

def displayResults(score, total_time, times_list, streak_record):
    print("\n===== QUIZ RESULTS =====")
    print(f"Your total score: {score}/100")
    print(f"Total time taken: {total_time:.2f} seconds")
    print(f"Average time per question: {total_time/10:.2f} seconds")
    print(f"Longest correct answer streak: {streak_record}")
    
    if score >= 90:
        grade = "A+"
    elif score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    elif score >= 50:
        grade = "D"
    else:
        grade = "F"
    print(f"Your rank: {grade}")
    print("========================\n")
def playQuiz():
    level = displayMenu()
    score = 0
    total_time = 0
    times_list = []
    current_streak = 0
    streak_record = 0
    
    for i in range(1, 11):
        print(f"\n--- Question {i}/10 ---")
        num1, num2 = randoming(level)
        operation = decideOperation()
        
        userAnswer, time_taken = displayProblem(num1, num2, operation)
        total_time += time_taken
        times_list.append(time_taken)
        
        correct, correctAnswer = isCorrect(num1, num2, operation, userAnswer)
        
        if correct:
            print(f"✅ Correct! +10 points (Time: {time_taken}s)")
            score += 10
            current_streak += 1
            if current_streak > streak_record:
                streak_record = current_streak
            if current_streak >= 3:
                print(f"🔥 {current_streak} question streak! Keep it up!")
        else:
            current_streak = 0
            print(f"❌ Wrong! Try again.")
            provideHint(num1, num2, operation, correctAnswer)
            
            userAnswer, time_taken2 = displayProblem(num1, num2, operation)
            total_time += time_taken2
            
            correct, _ = isCorrect(num1, num2, operation, userAnswer)
            
            if correct:
                print(f"✅ Correct on second try! +5 points (Time: {time_taken2}s)")
                score += 5
            else:
                print(f"❌ Wrong again. The correct answer was {correctAnswer}.")
    
    displayResults(score, total_time, times_list, streak_record)
def main():
    while True:
        playQuiz()
        again = input("Do you want to play again? (y/n): ").lower()
        if again != 'y':
            print("Thanks for playing! Goodbye 👋")
            break

# Run the game
if __name__ == "__main__":
    main()