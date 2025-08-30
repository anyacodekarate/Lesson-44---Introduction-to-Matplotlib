import matplotlib.pyplot as plt
import numpy as np

studentname=["Anya","Pooja","Aryavrat","Aayush","Rahul"]
studentsmarks=[80,78,20,68,55]

student_perc=[]

for x in studentsmarks:
    res=(x/80)*100
    student_perc.append(res)
print(student_perc)

def markschart():
    plt.plot(studentname,studentsmarks)
    plt.xlabel("Student's Names")
    plt.ylabel("Student's Marks")
    plt.title("STUDENT'S MARKS")
    plt.show()
markschart()

def percchart():
    plt.bar(studentname,student_perc)
    plt.xlabel("Student's Name")
    plt.ylabel("Student's Percentage")
    plt.title("Student's Percentage")
    plt.show()
percchart()
