def ask_question(question,correct_anwser):
    anwser = input(question)
    if anwser.lower().strip() == correct_anwser.lower().strip():
        return True
    else:
        print('Wrong') 
        print("The correct anwser is :",correct_anwser)
        return False

tries = 0

if ask_question("What is 5*3 ?: ","15"):
    print('Correct!!')
    tries = tries+1
else:
    print('Next question')    

if ask_question("What is the capital of Greece ?: ","Athina"):
    print("Correct!!!")
    tries = tries + 1
else:
    print('Next question')
              
if ask_question ('How many colors are there in a rainbow ?: ','7'):
    print('sosta')
    tries = tries + 1
else:
    print('Next question')

if ask_question ('What is the xshara ?: ','car'):
    print('ok!!!')
    tries = tries+1
else:
    print('finish')

print('You got :',tries,'correct anwsers')
percentage = (tries/4)*100
print('Succes rate',percentage)
