# write a program which accepts a two numbers and prints addititon, substraction, division and multiplication

def addition(no1, no2):
    result = 0
    result = no1 + no2
    return result

def substraction(no1, no2):
    result = 0
    result = no1 - no2
    return result

def multi(no1, no2):
    result = 0
    result = no1 * no2
    return result

def division(no1, no2):
    result = 0
    result = no1 / no2
    return result


def main():
    no1 = int(input("Enter a first number :"))
    no2 = int(input("Enter a second number :"))
    ans = addition(no1, no2)
    print("Addition is :", ans)

    ans = substraction(no1, no2)
    print("Substraction is :", ans)

    ans = multi(no1, no2)
    print("Multiplication is :", ans)

    ans = division(no1, no2)
    print("Division is :", ans)



if __name__ == "__main__":
    main()



"""
resposne:

Enter a first number :4
Enter a second number :6
Addition is : 10
Substraction is : -2
Multiplication is : 24
Division is : 0.6666666666666666


Enter a first number :45
Enter a second number :3
Addition is : 48
Substraction is : 42
Multiplication is : 135
Division is : 15.0
"""