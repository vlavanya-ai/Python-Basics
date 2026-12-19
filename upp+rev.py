s = "learning"
result = ""
for i in s:
    if 'a' <= i <= 'z':
        result += chr(ord(i) - 32)
    else:
        result += i
rev = ""
for i in result:
    rev = i + rev
print(rev)