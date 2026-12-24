# write a program hich accepts one number and prints its factor

# create empty list, iterate values where it id divisible to no1 and append only those into list

def factor_num(no1):
    data = list()
    for i in range(1, no1+1):
        if no1 % i == 0:
            data.append(i)
    return data



def main():
    no1 = int(input("Enter a number :"))
    ans = factor_num(no1)
    print("Factor of number is :", ans)

if __name__ == "__main__":
    main()



"""
resposne:

Enter a number :12
Factor of number is : [1, 2, 3, 4, 6, 12]


Enter a number :340
Factor of number is : [1, 2, 4, 5, 10, 17, 20, 34, 68, 85, 170, 340]
"""