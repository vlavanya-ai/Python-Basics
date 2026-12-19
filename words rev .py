s = "Hello World from Java"
word = ""
result = ""
for i in s:
    if i != " ":
        word += i
    else:
        result = word + " " + result
        word = ""
result = word + " " + result

print(result)