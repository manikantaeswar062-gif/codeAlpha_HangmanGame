import random

# Different word list
words = [ "camera", "gaming", "college", "network"]

# Select random word
secret_word = random.choice(words)

# Store guessed letters
guessed = []

# Total chances
chances = 6

print("🎮 Welcome to CodeAlpha Hangman Game")

while chances > 0:
    display = ""

    # Show guessed letters
    for letter in secret_word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    # Win condition
    if "_" not in display:
        print("🎉 You Won the Game!")
        break

    # User input
    guess = input("Enter a letter: ").lower()

    # Already guessed
    if guess in guessed:
        print("⚠️ Letter already used!")
        continue

    guessed.append(guess)

    # Correct guess
    if guess in secret_word:
        print("✅ Correct Letter!")

    # Wrong guess
    else:
        chances -= 1
        print("❌ Wrong Letter!")
        print("Remaining Chances:", chances)

# Lose condition
if chances == 0:
    print("\n💀 Game Over!")
    print("Correct Word was:", secret_word)