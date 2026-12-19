s = "HelloWorld"
result = ""
for i in s:
    result += chr(ord(i) + 2)
print(result)