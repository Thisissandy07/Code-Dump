import random
print("You have seven chances to guess a number")
low = 1
high = 100
print("the number lies between 1 and 100")
num = random.randint(low, high)
chance = 7
guesses = 0
while guesses <= chance:
    guesses += 1
    guess = input("guess a number")
    if int(guess) == num:
        print("you got the correct answer in" ,guesses,"guesses")
        break
    elif int(guess) > num:
        print("too high, try a lower number, you have ", chance - guesses ,"guesses left")

    elif int(guess) < num:
        print("too low, try a higher number,you have ", chance - guesses ,"guesses left")
if guesses > chance:
    print(" the number is", num, "you have no guesses left, try again next time")