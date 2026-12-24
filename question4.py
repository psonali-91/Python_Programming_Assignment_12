# write a program which accepts a one number and prints that many numbers starting from 1

def newlist(no1):
    data = list()
    for i in range(1, no1+1):
        data.append(i)
    return data

def main():
    no1 = int(input("Enter a number :"))
    ans = newlist(no1)
    print("list of numbers :", ans)

if __name__ == "__main__":
    main()


"""
response:

Enter a number :5
list of numbers : [1, 2, 3, 4, 5]

Enter a number :12
list of numbers : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]

"""