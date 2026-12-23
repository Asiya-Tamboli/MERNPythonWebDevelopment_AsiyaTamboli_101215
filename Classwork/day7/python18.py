import pkg.maths as m

def function1():
    

    num1 = int(input("Enter num1 = "))
    num2 = int(input("Enter num2 = "))

    sum = m.add(num1,num2)

    print(f"Addition = {sum}")


def function2():

    num1 = int(input("Enter num1 = "))
    num2 = int(input("Enter num2 = "))

    sum = m.add(num1,num2)

    print(f"Addition = {sum}")

def function3():
    import pkg.maths as m

    num1 = int(input("Enter num1 = "))
    num2 = int(input("Enter num2 = "))

    sum = m.sub(num1,num2)

    print(f"Subtraction = {sum}")

def function4():
    from pkg.maths import mul

    num1 = int(input("Enter num1 = "))
    num2 = int(input("Enter num2 = "))

    mul = mul(num1,num2)

    print(f"Multiplication = {mul}")

def function5():
    from pkg.maths import div as d

    num1 = int(input("Enter num1 = "))
    num2 = int(input("Enter num2 = "))

    div = d(num1,num2)

    print(f"Division = {div}")

function5()