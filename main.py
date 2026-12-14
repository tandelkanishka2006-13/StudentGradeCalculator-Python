def calculate_grade(percentage):
    if percentage>=90:
        return "A"  
    elif percentage>=75:
        return "B"
    elif percentage>=60:
        return "C"
    elif percentage>=40:
        return "D"
    else:
        return "Fail"

print("========STUDENT GRADE CALCULATOR========")
name=input("Enter student name:")
rollno=int(input("Enter roll no:"))

subjects=["English","Maths","Science","Computer","History","Geography"]

marks=[]

for subject in subjects:
    mark=float(input("Enter marks for "+subject+": "))
    marks.append(mark)

total=sum(marks)
percentage=total/len(subjects)
grade=calculate_grade(percentage)

print("\n========STUDENT RESULT=========")
print("Student name:",name)
print("Roll No:",rollno)
print("Total marks:",total,"/600")
print("Percentage:",percentage,"%")
print("Grade:",grade)
