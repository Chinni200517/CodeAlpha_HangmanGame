import random

words = ["python", "code", "intern", "project", "alpha"]
word = random.choice(words)
guessed = ["_"] * len(word)
attempts = 6

print("Welcome to Hangman!")

while attempts > 0 and "_" in guessed:
    print("\nWord:", " ".join(guessed))
    guess = input("Enter a letter: ").lower()

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
    else:
        attempts -= 1
        print(f"Wrong! Attempts left: {attempts}")

if "_" not in guessed:
    print("🎉 You Won! Word:", word)
else:
    print("❌ You Lost! Word was:", word)