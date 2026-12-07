"""Task 1: Text-based Hangman Game for CodeAlpha Python Programming Internship."""

import random

WORDS = ["python", "coding", "intern", "script", "laptop"]
MAX_INCORRECT_GUESSES = 6


def format_word_progress(secret_word: str, guessed_letters: list[str]) -> str:
    """Return the secret word with unguessed letters masked as underscores."""
    return " ".join(letter if letter in guessed_letters else "_" for letter in secret_word)


def get_valid_guess(guessed_letters: list[str]) -> str:
    """Prompt the player until a new single alphabetic letter is entered."""
    while True:
        guess = input("Enter a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabetic letter (a-z).")
            continue
        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
            continue
        return guess


def play_hangman() -> None:
    """Run one round of the text-based Hangman game."""
    secret_word = random.choice(WORDS)
    guessed_letters: list[str] = []
    incorrect_guesses = 0

    print("=== Welcome to Hangman ===")
    print(f"Guess the word one letter at a time. You have {MAX_INCORRECT_GUESSES} incorrect guesses.\n")

    while incorrect_guesses < MAX_INCORRECT_GUESSES:
        progress = format_word_progress(secret_word, guessed_letters)
        print(f"Word: {progress}")
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")
        print(f"Incorrect guesses left: {MAX_INCORRECT_GUESSES - incorrect_guesses}")

        if "_" not in progress:
            print(f"\nCongratulations! You guessed the word '{secret_word}'!")
            return

        guess = get_valid_guess(guessed_letters)
        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"Good guess! '{guess}' is in the word.\n")
        else:
            incorrect_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.\n")

    print(f"Game over! You ran out of guesses. The word was '{secret_word}'.")


if __name__ == "__main__":
    play_hangman()
