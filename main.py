import random

def load_dictionary(file_path):
    with open(file_path) as file:
        words = [line.strip() for line in file]
    return words

def is_valid(guess, guesses):
    return guess in guesses

def evaluate_guesses(guess, word):
    result = ""

    for i in range(5):
        if guess[i] == word[i]:
            result += "\033[32m" + guess[i]
        elif guess[i] in word:
                result += "\033[33m" + guess[i]
        else:
            result += "\033[0m" + guess[i]
            
    return result + "\033[0m"

def wordle(guesses, answers):
    print("Welcome to Wordle! Get 6 chances to guess a word: ")
    secret_word = random.choice(answers)

    attempts = 1
    max_attempts = 6

    while attempts <= max_attempts:
        guess = input("Enter a guess #" + str(attempts) + ": ").lower()
        if not is_valid(guess, guesses):
            print("Invalid Guess. Please enter a english word with 5 letters")
            continue
        if guess == secret_word:
            print("Congratulations! You guessed the secret word" ,secret_word)
            break

        attempts += 1
        feedback = evaluate_guesses(guess, secret_word)
        print(feedback)

        if attempts > max_attempts:
            print("Game over. The secret word was:", secret_word)

guesses = load_dictionary("guesses.txt")
answers = load_dictionary("answers.txt")

wordle(guesses, answers)
