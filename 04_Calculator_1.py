while True:
    a=int(input('Enter a number'))
    b=int(input('Enter a second number'))

    mode = input('Enter an operation : +,-,*,/')
    choice = input('Press Enter to continue or q to quit ')
    if choice.lower()=="q":
        break
        print('The calculator ha been closed')

    if mode == "+":
        result = a+b
    elif mode == "-":
        result = a-b
    elif mode == "*":
        result = a*b
    elif mode == "/":
        if b != 0:
            result = a/b
            print("Result:",result)
        else:
            print('Division by zero is not allowed')
    else:
        print('Please enter one of the available operators')
    print("Result",result)
