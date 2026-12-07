import random
randomnumber=random.randint(1,20)
print("You'll have 5 guesses to get the number correctly")

for noguesses in range (1,6):
    guess=int(input("Guess the number between 1 and 20: "))

    
    if guess <randomnumber:
        print("Your guess is too low")
    elif guess > randomnumber:
        print("Your guess is too high")
    else:
        break

if guess == randomnumber:
    print(f'You have guessed correctly, it took you {noguesses} guesses to get it')

else:
    print('You have failed to guess correctly')
print("\nWould you like to try again? y/n: ")
tryagain=input('> ')

if tryagain== y:
