print("-----------------Q1----------------------")

numbers = [10, 20, 30, 40, 50]

print("Original List:", numbers)

numbers.append(60)
print("After Adding:", numbers)

numbers.remove(30)
print("After Removing:", numbers)

print("Updated List:", numbers)


print("-----------------Q2----------------------")

student = ("Asiya", 135, "SY B.Tech", 85)

print("Student Details:", student)

print("Name:", student[0])
print("Roll Number:", student[1])
print("Standard:", student[2])
print("Marks:", student[3])

try:
    student[3] = 90
except TypeError as e:
    print("Error:", e)

print("-----------------Q3----------------------")

numbers = {10, 20, 30, 20, 40, 10}

print("Original Set:", numbers)

numbers.add(50)
print("After Adding:", numbers)

numbers.remove(30)
print("After Removing:", numbers)

print("-----------------Q4----------------------")

student = {
    "Name": "Asiya",
    "Roll Number": 135,
    "Standard": "SY B.Tech",
    "Marks": 85
}

print("Student Information:", student)

print("\nKeys and Values:")
for key, value in student.items():
    print(key, ":", value)

student["Marks"] = 90
print("\nAfter Updating Marks:", student)

student["City"] = "Pune"
print("\nAfter Adding New Key:", student)

print("-----------------Q5----------------------")

marks = [
    [80, 85, 90],
    [75, 88, 92],
    [70, 82, 86]
]

print("Student Marks:", marks)

print("Second Student Marks:", marks[1])

print("Third Subject Marks of First Student:", marks[0][2])

print("-----------------Q6----------------------")

numbers = [10, 20, 30, 40, 50]

total = 0

print("List Elements:")

for num in numbers:
    print(num)
    total = total + num

print("Sum of All Elements:", total)

print("-----------------Q7----------------------")

import math

num = 25
result = math.sqrt(num)
print("Square Root of", num, ":", result)

num = 5
result = math.factorial(num)
print("Factorial of", num, ":", result)

print("-----------------Q8----------------------")

from pkg.operation import addition, subtraction

result1 = addition(10, 5)
print("Addition:", result1)

result2 = subtraction(10, 5)
print("Subtraction:", result2)

print("-----------------Q9----------------------")

subjects = {
    "Python": [85, 90, 80],
    "Java": [75, 88, 92],
    "DBMS": [80, 85, 95],
    "CN": [70, 82, 86]
}

for subject, marks in subjects.items():
    print(subject, ":", marks)