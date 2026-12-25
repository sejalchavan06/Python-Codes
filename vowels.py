def check(ch):
    if ch in "aeiouAEIOU":
        print("Vowel")
        
    else:
        print("Consonant")

ch = input("Enter character: ")

check(ch)