import random

def get_hangman_art(remaining_guesses):
    # ASCII art stages representing 6 down to 0 lives
    stages = [
        # 0 lives: Dead / Complete Hangman
        """
           --------
           |      |
           |      O
           |     /|\\
           |     / \\
           |
        --------
        """,
        # 1 life left: One leg
        """
           --------
           |      |
           |      O
           |     /|\\
           |     /
           |
        --------
        """,
        # 2 lives left: Both arms
        """
           --------
           |      |
           |      O
           |     /|\\
           |
           |
        --------
        """,
        # 3 lives left: One arm
        """
           --------
           |      |
           |      O
           |     /|
           |
           |
        --------
        """,
        # 4 lives left: Torso
        """
           --------
           |      |
           |      O
           |      |
           |
           |
        --------
        """,
        # 5 lives left: Head
        """
           --------
           |      |
           |      O
           |
           |
           |
        --------
        """,
        # 6 lives left: Empty gallows
        """
           --------
           |      |
           |
           |
           |
           |
        --------
        """
    ]
    return stages[remaining_guesses]

def play_hangman():
    # 1. Predefined list of 5 words
    word_list = ["python", "programming", "developer", "computer", "coding"]
    
    # Randomly select a word from the list
    secret_word = random.choice(word_list)
    
    # Track guessed letters
    guessed_letters = []
    
    # Limit incorrect guesses to 6
    incorrect_guesses_left = 6

    print("--- Welcome to Hangman! ---")
    print("Try to guess the secret word letter by letter.")

    # Main game loop
    while incorrect_guesses_left > 0:
        # Print the visual hangman state
        print(get_hangman_art(incorrect_guesses_left))
        
        # Display the current state of the word (e.g., p _ t h _ _ )
        displayed_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                displayed_word += letter + " "
            else:
                displayed_word += "_ "
        
        print(f"Word: {displayed_word.strip()}")
        print(f"Incorrect guesses remaining: {incorrect_guesses_left}")
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")

        # Check if the player has guessed all the letters
        if "_" not in displayed_word:
            print(f"\n🎉 Congratulations! You guessed the word: '{secret_word}'!")
            break

        # Get player input
        guess = input("\nGuess a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Invalid input. Please enter a single letter.")
            continue
        
        if guess in guessed_letters:
            print(f"⚠️ You already guessed the letter '{guess}'. Try a different one.")
            continue

        # Add the guess to our tracked list
        guessed_letters.append(guess)

        # Check if the guess is correct
        if guess in secret_word:
            print(f"✅ Good job! '{guess}' is in the word.")
        else:
            print(f"❌ Oops! '{guess}' is not in the word.")
            incorrect_guesses_left -= 1

    # If the loop finished because they ran out of guesses
    else:
        print(get_hangman_art(0))  # Show the final complete hangman
        print(f"💥 Game Over! You ran out of guesses. The word was '{secret_word}'.")

# Run the game
if __name__ == "__main__":
    play_hangman()