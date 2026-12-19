s = "hello"
indices = [1, 3]
replacement = "*"           
result = ""
for i in range(len(s)):
    if i in indices:
        result += replacement
    else:
        result += s[i]

print(result)