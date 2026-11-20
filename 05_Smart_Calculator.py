print('======SMART CALCULATOR======')
while True:
    print('MAIN-MENU \n1-Addition\n2-Subtraction\n3-Multiplication\n4-Division\n5-Exit')

    choise = input('Choose an operation from 1 to 5')

    if choise == "5":
        print('You choose to exit')
        break

    if choise not in ("1","2","3","4"):
        print('Please enter a number from 1 to 5')
        continue
    try:
        a=float(input('Enter the first number'))
        b=float(input('Enter the second number'))

        if choise == "1":
            anwser = a+b
        elif choise == "2":
            anwser = a-b
        elif choise == "3":
            anwser = a*b
        elif choise == "4":
            if b == 0:
                print('Division by zero is not allowed')
            else:
                anwser = a/b
        print('The result is :',anwser)
    except ValueError:
        print('Invalid input.Please enter numbers')



    
            
                    

    


                    

    


                    

    
