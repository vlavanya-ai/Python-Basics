s = "Programming"
unique = True
for i in range(0, 11):
    for j in range(i + 1, 11):
        if s[i] == s[j]:
            unique = False
            break

    if unique == False:
        break
if unique:
    print("All characters are unique")
else:
    print("Characters are not unique")