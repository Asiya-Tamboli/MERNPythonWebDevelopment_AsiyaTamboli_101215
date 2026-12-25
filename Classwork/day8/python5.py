num1 = int(input("enter the num1: "))
num2 = int(input("enter the num2: "))

max=0

if num1>num2:
    max=num1
    print(f"num1 is max : {max}")

elif num1==num2:
    print("both number are equal")

else:
    max=num2
    print(f"num2 is max : {max}")
