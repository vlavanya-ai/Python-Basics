s = "open ai chat"
result = ""
for i in s:
    if i == " ":
        result += "_"
    else:
        result += i
print(result)