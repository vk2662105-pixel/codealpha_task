import random

# List of words
words = ["apple", "mango", "python", "computer", "school"]

# Random word select
word = random.choice(words)

guessed_letters = []
chances = 6

print(" HANGMAN GAME")

while chances > 0:
    display = ""

    # Display guessed letters
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    # Win condition
    if "_" not in display:
        print(" Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    # Check input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct")
    else:
        chances -= 1
        print("Wrong Chances left:", chances)

if chances == 0:
    print("\nGame Over")
    print("The word was:", word)