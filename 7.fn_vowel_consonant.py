def check_vowel(ch):
    if ch in ['a','e','i','o','u','A','E','I','O','U']:
        return "vowel"
    else:
        return "consonant"
    
ch=input("enter a character:")
print(check_vowel(ch))

