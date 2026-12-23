print("----------------Q1(sum)---------------")

num1 = int(input("enter the num1: "))
num2 = int(input("enter the num2: "))

sum= num1 + num2 
print(f"sum is {sum}")

print("----------------Q2(even-odd)---------------")

num = int(input("enter the num: "))

if num % 2 == 0:
    print("number is even")
else:
    print("number is odd")

print("----------------Q3(grade)---------------")

marks = int(input("enter the marks: "))

if marks >= 75:
    print("grade : distinction")
elif marks >= 60:
    print("grade : first class")
elif marks >= 50:
    print("grade : second class")
elif marks >= 35:
    print("grade : pass")
else:
    print("FAIL")


print("----------------Q4(calculator)---------------")

def calculator(a,b):
    add=a+b
    print(f"addition is : {add}")
    print("--------------------------------")

    sub=a-b
    print(f"substraction is : {sub}")
    print("--------------------------------")

    mul=a*b
    print(f"multiplication is : {mul}")
    print("--------------------------------")

    div=a/b
    print(f"divion is : {div}")
    print("--------------------------------")

calculator(10,20)


print("----------------Q5(lambda function)---------------")

square = lambda n: n * n
print(f"Square = {square(10)}")

print("--------------------------------")