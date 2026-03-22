import random

print("Welcome to the Number Guessing Game!")
print ("I'm thinking of a number between 1 and 100.")

def get_difficulty():
        print("Please select the difficulty level:")
        print("1. Easy   (10 chances)")
        print("2. Medium (5 chances)")
        print("3. Hard   (3 chances)")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Great! You have selected the Easy difficulty level.")
            return 10
        elif choice == "2":
            print("Great! You have selected the Medium difficulty level.")
            return 5
        elif choice == "3":
            print("Great! You have selected the Hard difficulty level.")
            return 3
        else:
            print("Please enter valid choice")


def get_valid_guess():
            guess = int(input("Enter your guess: "))
            return int(guess)
                   
def play_game():
    chances = get_difficulty()
    print("Let's start the game!")

    secret_number = random.randint(1, 100)
    attempts = 0

    while attempts < chances:
        guess = get_valid_guess()
        attempts += 1

        if guess == secret_number:
            print("Congratulations! You guessed the correct number in", attempts, "attempts.")
            return
        elif guess < secret_number:
            print("Incorrect! The number is greater than", guess)
        else:
            print("Incorrect! The number is less than",guess)

        print("You have", chances - attempts, "chances left.")

    print("Sorry, you've used all your chances. The correct number was", secret_number)

play_game()
