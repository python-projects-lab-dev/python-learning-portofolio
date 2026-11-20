import pandas as pd
import matplotlib.pyplot as plt
import random

print('=============== SMART STUDENT MANAGER ==============')

students = {}

# 1. function to add a student

def add_student():
    name = input("Enter the students name")

    if name == "":
        print('You did not enter a name')
        return
    if name in students:
        print('This name already exist')
        return
    try:
        grade = float(input('Enter the students grade (1-10)'))

        if grade < 0 or grade > 10:
            print('The gradebmust be between 1 and 10')
        else:
            students[name] = grade
            print('Student added successfully')
    except ValueError:
        print('Please enter a numeric grade')

# 2.  Function to display students

def show_students():

    if len(students)==0:
        print('There are no students')
        return
    print('\n====== STUDENT LIST =====')

    for name,grade in students.items():
        print(name,":",grade)

# 3. Statistics function


def show_statistics():

    if len(students) == 0:
        print('There is no data')
        return
    grades =pd.series(students)

    print("\n======STATISTICS=======")

    print('Average Grade:',grades.means())
    print('Highest Grade:',grades.max())
    print('Lowest Grade:',grades.min())
    print('Top student:',grades.idmax())

#. Math Quiz Function


def math_quiz():

    number1 = random.randint(1,20)
    number2 = random.randint(1,20)

    print('\n======MATH QUIZ======')

    print('What is',number1,'+',number2,'?')

    try:
        answer = int(input('Your anwser:'))
                     
        if answer == (number1 + number2):
            print('Correct')
        else:
            print('Wrong!, The correct anwser is:',number1+number2)
    except ValueError:
        print('You must enter an integer')

#5. Graph Creation Function

def create_graph():

    if len(students)==0:
        print('There is no data to create a graph;')
        return
    grades = pd.series(students)

    plt.plot(grades.index,grades.values,marker='o',linestyle='-')
    plt.title('Student Grades')
    plt.xlabel('Students')
    plt.ylabel('Grades')

    plt.xticks(rotation=45)

    plt.grid(True)
    plt.tight_layout()

    plt.show()

#6. CSV Saving Function

def save_data():
    if len(students)==0:
        print('There is no data to save')
        return
    df = pd.DataFrame(list(students.items()),columns=['Student','Grades'])

    df.to_csv('students.csv',index=False,encoding='utf-8-sig')

    print('The data has been saved to students.csv!')

#===================================
#MAIN PROGRAM
#===================================

while True:

    print('\n====== SMART STUDENT MANAGER======')

    print('1.Add Student')
    print('2.Display Students')
    print('3.Grade Statistics')
    print('4.Math Quiz')
    print('5.Create Graph')
    print('6.Save to CSV')
    print('7.Exit')

    choice = input('Choose an option (1-7):')

    if choice == "1":
        add_student()
    elif choice == "2":
        show_students()
    elif choice == "3":
        show_statistics()
    elif choice == "4":
        math_quiz()
    elif choice == "5":
        create_graph()
    elif choice =="6":
        save_data()
    elif choice == "7":
        print('Thank you for using Smart Student Manager.Goodbye!')
        break
    else:
        print('Invalid choise.Please try again')
    































    
        

    
