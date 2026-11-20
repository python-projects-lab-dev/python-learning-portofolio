num =(input('Lets prsctice the multiplication table of :'))
score = 0
for i in range (0,11):
    wrong = True
    mistakes = 0
    
    while wrong:
        question = f"{i} * {num} ="
        anwser = input(question)
        if int(anwser) == i * int(num):
            print('ok')
            score=score+1
            wrong = False      
        else:
            mistakes = mistakes + 1
            if mistakes == 3:
                print('You made 3 consecutive mistakes.No more atempts!')
                break
            print('Incorrect! Try again :')
    if mistakes == 3:
        break
print('The number of correct anwsers is :',score,'out of 10')         
