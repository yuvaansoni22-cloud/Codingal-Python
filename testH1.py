
import time
import random

while True:
    secret = random.randint(1, 50)
    lives = 5

    print("                       NUMBER GUESSING GAME! 1 - 50!")

    while lives > 0:
        try:
            ans = int(input("Guess the secret number: "))
        except ValueError:
            print("Try again.")
            time.sleep(1.7)
            continue

        if ans > 50:
            print("Only numbers between 1 - 50.")
            time.sleep(1.7)

        elif ans <= 0:
            print("NO ZERO'S OR NEGATIVE NUMBERS!")
            time.sleep(1.7)

        elif ans == secret:
            print(f"YOU GOT THE SECRET NUMBER, {secret}, IN {lives} lives!")
            time.sleep(1.7)
            break

        elif ans > secret:
            lives -= 1
            print("TOO HIGH! YOU ONLY HAVE", lives, "LIVES!")
            time.sleep(1.7)

        elif ans < secret:
            lives -= 1
            print("TOO LOW! YOU ONLY HAVE", lives, "LIVES!")
            time.sleep(1.7)

        if lives == 0:
            print("GAME OVER!")
            print("THE SECRET NUMBER WAS", secret)

    again = input("DO YOU WANT TO PLAY AGAIN? (YES/NO): ").lower()

    if again == "yes" or again == "y":
        print("STARTING A NEW GAME...")
        time.sleep(1)

    elif again == "no" or again == "n":
        print("THANKS FOR PLAYING!")
        break

    else:
        print("INVALID ANSWER!")

    