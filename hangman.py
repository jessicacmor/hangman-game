#!/usr/bin/env python3
"""
A command-line Hangman game.

The program randomly selects a programming language from a predefined list,
and the player has 5 attempts to guess the word one letter at a time.
"""

# Python's built-in module allows a random word to be picked during the game
import random

from rich import print

# Create a list of possible secret words for the game
words = ["python", "java", "typescript", "javascript", "ruby", "swift"]

# Pick a random word from the "words" list, then store it in "chosen_word"
chosen_word = random.choice(words)

# Create a list of underscores matching the length of the secret word.
# E.g. if chosen_word is "java", this creates ["_", "_", "_", "_"].
# Shortcut syntax AKA a "list comprehension".
word_display = ["_" for _ in chosen_word]

# Set the starting number of wrong attempts allowed before losing the game
attempts = 5

# Print a welcome message to the player's screen
print("Welcome to Hangman!")
# Explain how the game works
print("Guess the hidden word. It is the name of a programming language.")
print("You have 5 attempts before the man is hanged.")

# Start the main game loop. Loop stops either when the player wins the game or runs out of attempts.
while attempts > 0 and "_" in word_display:
    # Print a blank line, then join the underscores/letters with spaces
    print("\n" + " ".join(word_display))
    
    # Ask the user to type a letter and convert it to lowercase
    guess = input("Guess a letter: ").lower()
    
    # Check if the guessed letter exists anywhere inside the secret word
    if guess in chosen_word:

        # Loop through the secret word to find every position where the letter appears.
        # enumerate() gives us both the position (index) and the character (letter) at the same time.
        for index, letter in enumerate(chosen_word):
            
            # If the letter at this specific position matches the user's guess...
            if letter == guess:
                # ...replace the underscore at that exact position with the guessed letter
                word_display[index] = guess
    
    # If the guessed letter is NOT in the secret word, run this block instead
    else:
        print("That letter doesn't appear in the word.")
        # Subtract 1 from the remaining attempts. Alternative: attempts = attempts - 1
        attempts -= 1

# The loop ends if the player won OR ran out of attempts.

# Check if all underscores are gone/the secret word was fully guessed
if "_" not in word_display:
    print("Congratulations, your guess is correct!")
    print(f"The secret word was [bold]{"".join(word_display)}[/bold].")
    print("You survived!")

# Otherwise, the loop ended because "attempts" hit 0
else:
    print("Game over! The hidden word was: " + chosen_word)
    print("You died!")