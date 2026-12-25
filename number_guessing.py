
import random
import string

# Number Guessing Game
def number_guessing_game():
    print("\n--- NUMBER GUESSING GAME ---")

    number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    while attempts < max_attempts:
        guess = int(input("Guess a number (1-100): "))
        attempts += 1

        if guess == number:
            score = (max_attempts - attempts + 1) * 10
            print("Congratulations! Correct guess!")
            print("Attempts:", attempts)
            print("Your score:", score)
            return

        elif guess < number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")

    print("Game over!")
    print("The correct number was:", number)
    print("Your score: 0")


# Word Counter
def word_counter():
    print("\n--- WORD COUNTER ---")

    try:
        with open("sample.txt", "r") as file:
            text = file.read()

        words = text.lower().split()
        clean_words = []

        for word in words:
            word = word.strip(string.punctuation)
            if word:
                clean_words.append(word)

        frequency = {}

        for word in clean_words:
            frequency[word] = frequency.get(word, 0) + 1

        print("Total words:", len(clean_words))
        print("Unique words:", len(frequency))
        print("\nWord Frequency:")

        for word, count in frequency.items():
            print(word, ":", count)

    except FileNotFoundError:
        print("sample.txt file not found!")


# Main Menu
while True:
    print("\n===== PROJECT 02 =====")
    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        number_guessing_game()
    elif choice == "2":
        word_counter()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
