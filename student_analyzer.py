students = [
    ("Ali", 85),
    ("Sara", 42),
    ("Ahmed", 67),
    ("Zara", 30),
    ("Ayesha", 90),
    ("Usman", 55)
]
#empty lists and strings
passed=[]
failed=[]
topper=[]
answer0="yes"

total_marks=0
highest_marks=0
top_student=""
#loop for students
for name,marks in students:
    total_marks=total_marks+marks
    name=name.upper()
    if marks>=80:
        topper.append(name)
      
    elif marks>=50:
        passed.append(name)
      
    else:
        failed.append(name)
     
    if marks>highest_marks:
        highest_marks=marks
        top_student=name

        

# no of students failed and passed and their lists
print("Failed : ",failed)
print("Topper : ",topper)
print("Passed : ",passed)
print("No of failed students:",len(failed))
print("No of passed students:",len(passed)+len(topper))

question=input("enter name to find student:")
question=question.upper()
if question in failed:
    print("student failed")
elif question in passed or question in topper:
    print("student passed")
else:
    print("student not found")
#percentage 
answer=input("would you like to know the percentage of passed students to total: ")
percentage= ((len(passed)+len(topper))/len(students))*100
if answer.strip().lower()== answer0:
    print("the pecentage of passed by total are",percentage)
else:
    print("no worries")
# average
answer1=input("would you like to know the average marks of class: ")
average=total_marks/len(students)
if answer1.strip().lower()== answer0:
    print(average)
else:
    print("no worries")
answer2=input("would you like to know the heighest marks of class: ")
if answer2.strip().lower()== answer0:
    print("highest marks are",highest_marks,"of ",top_student)
else:
    print("no worries")

