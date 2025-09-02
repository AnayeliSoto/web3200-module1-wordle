import random
from datetime import datetime

def load_words(path):
    try:
        with open(path, 'r') as file:
            return [word.strip().lower() for word in file if len(word.strip()) == 5 and word.strip().isalpha()]
    except FileNotFoundError:
        print(f"Error: The word list file '{path}' was not found.")
        return []

def pick_word(words):
    return random.choice(words)

def get_guess(valid_words):
    while True:
        guess = input("Enter your 5-letter guess: ").lower().strip()
        if len(guess) != 5:
            print("Invalid input: Must be exactly 5 letters.")
        elif not guess.isalpha():
            print("Invalid input: Only alphabetic characters are allowed.")
        elif guess not in valid_words:
            print("Invalid guess: Word not in word list.")
        else:
            return guess

def score_guess(guess, target):
    result = []
    target_list = list(target)
    guess_list = list(guess)
   
    for i in range(5):
        if guess_list[i] == target_list[i]:
            result.append(("G", guess_list[i])) 
            target_list[i] = None
        else:
            result.append((None, guess_list[i]))

    for i in range(5):
        if result[i][0] is None and result[i][1] in target_list:
            result[i] = ("Y", result[i][1])  
            target_list[target_list.index(result[i][1])] = None
        elif result[i][0] is None:
            result[i] = ("X", result[i][1]) 
    return result

def print_feedback(scores):
    output = []
    for code, letter in scores:
        output.append(f"[{code}]{letter}")
    print("Feedback:", ' '.join(output))

def log_result(target, attempts_used, won, log_file="game_log.txt"):
    try:
        with open(log_file, 'a') as file:
            timestamp = datetime.now().isoformat()
            result = "WIN" if won else "LOSS"
            file.write(f"{timestamp} - Target: {target}, Attempts: {attempts_used}, Result: {result}\n")
    except Exception as e:
        print(f"Error writing to log file: {e}")

def main():
    words = load_words("words.txt")
    if not words:
        return

    target_word = pick_word(words)
    attempts = 0
    max_attempts = 6

    print("Welcome to Wordle CLI!")
    while attempts < max_attempts:
        guess = get_guess(words)
        attempts += 1
        feedback = score_guess(guess, target_word)
        print_feedback(feedback)

        if guess == target_word:
            print(f"Congratulations! You guessed the word in {attempts} attempts.")
            log_result(target_word, attempts, True)
            return

    print(f"Game Over! The word was: {target_word}")
    log_result(target_word, attempts, False)

if __name__ == "__main__":
    main()
