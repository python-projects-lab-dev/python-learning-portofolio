import pandas as pd

grades = [2,5,3,4,5,9,10,3,4,3]

myvar1 = pd.Series(grades)

print(myvar1.to_string())
print("-----")

myvar2=pd.Series(grades,index=["Antonis","Dimitra","Kostas","Maria","Eleni","Stylianos","Artemis","Areti","Nasos","Ioanna"])
print(myvar2.to_string())
print('Kostas grade is :')
print(myvar2["Kostas"])
print("Average grade: ",myvar2.mean())
print("Highest grade :",myvar2.max())
print("Lowest grade :",myvar2.min())
print("Student with the highest grade:",myvar2.idxmax())
print("Student with the lowest grade :",myvar2.idxmin())
print("Students who passed :",myvar2[myvar2>=5])
