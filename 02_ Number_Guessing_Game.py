import random

print('Guess a number between 1 and 100')

secret_number = random.randint(1,100)
attempts = 0

while True:
    num = int(input('enter a number :'))
    attempts = attempts  + 1
    if num < 1 or num >100:
        print('Please choose a number between 1 and 100')       
    elif num ==secret_number :
        print('Congratulations! You found the number!')
        print('You need',attempts,'attempts')

        if attempts <= 3:
            print('Excellent! You are very good!')
        elif attempts <=6:
            print('Well done')
        else:
            print('Good job!Keep practicing!')
        break
    elif num < secret_number :
        print('Try a higher number')
    else:
        print('Try a lower number')
