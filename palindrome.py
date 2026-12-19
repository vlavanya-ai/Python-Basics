s = "Java"
rev = ""
for i in s:
    rev = i + rev
if s == rev or s == "avaJ":
    print("Palindrome")
else:
    print("Not Palindrome")