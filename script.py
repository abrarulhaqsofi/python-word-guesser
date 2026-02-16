import linecache
import random

NUM_GUESSES = 5


def main():
    print("Guess the 5 letter word:")
    while True:
        secret_word = get_secret_word()
        print(f"You have {NUM_GUESSES} guesses to get it")
        num_guess = 1
        while num_guess <= NUM_GUESSES:
            guess = ""
            while len(guess) != 5 or not guess.isalpha():
                print(f"Enter guess {num_guess}")
                guess = input(">")
            clue = getClue(guess, secret_word)
            print(clue)
            num_guess += 1

            if guess == secret_word:
                break
            if num_guess > NUM_GUESSES:
                print("You ran out of guesses.")
                print(f"The answer was {secret_word}")
        print("Do you want to play again? (yes or no)")
        if not input().lower().startswith("y"):
            break
    print("Thanks for playing!")


def get_secret_word():
    num = random.randint(1, 444)
    filename = "words.txt"
    word = linecache.getline(filename, num)
    return word.strip()


def getClue(guess, secret_word):
    if guess == secret_word:
        return "You got it!"
    clue = ""
    secret_list = list(secret_word)
    for i in range(5):
        if guess[i] == secret_word[i]:
            clue += "W"
            secret_list[i] = None
        else:
            clue += "L"
    for i in range(5):
        if guess[i] in secret_list:
            temp = list(clue)
            temp[i] = "P"
            clue = "".join(temp)

    return clue


main()
