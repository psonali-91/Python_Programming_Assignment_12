# write a program which accepts a one number and prints that many numbers in reverse order

def newlist(no1):
    data = list()
    for i in range(1, no1+1):
        data.append(i)
    return data

def main():
    no1 = int(input("Enter a number :"))
    ans = newlist(no1)
    ans1 = (ans [::-1])
    print("list of numbers :", ans1)

if __name__ == "__main__":
    main()


"""
response:

Enter a number :5
list of numbers : [5, 4, 3, 2, 1]

Enter a number :8
list of numbers : [8, 7, 6, 5, 4, 3, 2, 1]

"""