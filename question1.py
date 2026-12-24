# Write a peogram which accepts a one character and check whether it is vowel or consonant


def vovelchar(vowel_char):
    result = ['a', 'e', 'i', 'o', 'u']
    if vowel_char.lower() in result:
        return True
    else:
        return False






def main():
    vowel_char = input("Enter a character :")
    ans = vovelchar(vowel_char)
    if ans:
        print("Character is vowel")
    else:
        print("Character is consonant")




if __name__ == "__main__":
    main()



"""

response:
Enter a character :a
Character is vowel

Enter a character :t
Character is consonant
"""