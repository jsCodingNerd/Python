import random

def random_no(attempt = 3):
    
    if (attempt == 0):
        print("There goes your last Chance! Better luck next time!")
        return

    number = int(input("Guess a number btn 1 to 100 : "))
    random_number = random.randint(1,100)

    if(number > random_number):
        print("A bit higher!")
    elif(number < random_number):
        print("A bit lower!")
    elif(number == random_number):
        print("You Win!")
        return

    if (attempt == 3):
        print("Too bad! Try again!")
    elif (attempt == 2):
        print("ohh! So close! Try again!")

    random_no(attempt-1)    

random_no()
