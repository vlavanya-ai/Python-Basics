arr = ["hello", "world", "code", "java"]
result = [arr[0]]
vowels = "aeiouAEIOU"
for i in range(1, len(arr)):
    previous = result[i - 1]
    current = arr[i]
    last = previous[-1]
    if last in vowels:
        count = 0
        for j in previous:
            count += 1
        current = current + str(count)
    elif '0' <= last <= '9':
        rev = ""
        for j in current:
            rev = j + rev
        current = rev
    else:
        count = 0
        for j in current:
            count += 1
        current = str(count) + current
    result.append(current)
print(result)