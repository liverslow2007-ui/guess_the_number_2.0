import random

###--------Introduction--------###

name = input("Enter your name: ")

###--------Rules--------###

print(f"Hello, {name}!!!\n\nThese are the rules: \n\n 1. First you choose your range.\n 2. You have 7 chances to guess the number\n 3. If you would like to reset the game write 'r' \n 4. At the end you could choose to play again by pressing 'y' \n 5. If you would like to exit write 'e'")

###--------Game code--------###

def guess_the_number() -> bool|None|str:
    range_num = input("Enter your range: ")
    try:
        range_num = int(range_num)
        if range_num < 1:
            print("Your range is invalid. Try again")
            return guess_the_number()
    except ValueError:
        print("Your range is invalid. Try again")
        return guess_the_number()

    attempts = 0
    num = random.randint(1, range_num)

    while attempts < 7:
        guess = input("Enter your guess: ").lower()
        if guess == "r":
            return guess_the_number()
        elif guess == "e":
            print("Exiting ....")
            return ''
        elif guess.isdigit():
            attempts += 1
            if int(guess) == num:
                print(f"Your guess is correct! You win, {name}!")
                return True
            elif int(guess) > num:
                print(f"Your guess is too high. Attempts: 7/{attempts}")
            elif int(guess) < num:
                print(f"Your guess is too low. Attempts: 7/{attempts}")
        else:
            print(f"Your guess is invalid. Try again")
            continue
    print("Well played. Next time you'll find it.")
    return False

###--------Game--------###

while True:
    game = guess_the_number()
    if game is str:
        returning = input("Would you like to return: ").lower()
        if returning == "y":
            continue
        else:
            print(f"Thank you for playing. Goodbye, {name}!")
            break
    elif game is True or game is False:
        retry = input("Would you like to retry: ").lower()
        if retry == "y":
            continue
        else:
            print(f"Thank you for playing. Goodbye, {name}!")
            break

