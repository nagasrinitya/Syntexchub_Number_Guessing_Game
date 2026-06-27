import random

print("=" * 40)
print("🎯 Welcome to Number Guessing Game!")
print("=" * 40)

secret_number = random.randint(1, 100)
attempts = 0

print("I have selected a number between 1 and 100.")
print("Can you guess it?")

while True:
    try:
        guess = int(input("\nEnter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("📉 Too low! Try again.")
        elif guess > secret_number:
            print("📈 Too high! Try again.")
        else:
            print(f"\n🎉 Congratulations!")
            print(f"You guessed the correct number: {secret_number}")
            print(f"Total attempts: {attempts}")
            break

    except ValueError:
        print("❌ Please enter a valid number.")