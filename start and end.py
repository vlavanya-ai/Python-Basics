s = "Abcdef"
vowels = "aeiouAEIOU"
if s[0] in vowels and s[-1] not in vowels:
    print("Valid")
else:
    print("Not Valid")