#Guess the word
import random
def guess_the_word():
    word_list = ['banana','apple','toy','slipper','mango','bunny','rocket']
    secret_word = random.choice(word_list)
    guessed_word = ["_"] * len(secret_word)
    attempts = 3
    guessed_letters = []

    print("Welcome to the guess the word game!")
    print(" ".join(guessed_word))

    while attempts > 0 and "_" in guessed_word : 
        guess = input("Guess a letter : ").lower()

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue
        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"Good Job! {guess} is in the word!")
        for i, letter in enumerate(secret_word):
            if (letter == guess):
              guessed_word[i] = guess
        else:
            print(f"Sorry! {guess} is not in the word!")
            attempts-=1
            print(f"You have {attempts} attempts left.")

        print(" ".join(guessed_word))

    if "_" not in guessed_word:
        print("Congratulations!You guessed the word ",secret_word)
    else:
        print("You are out of the words! The word was ",secret_word)

guess_the_word()
