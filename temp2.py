temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
result = []
for i in range(len(temperatures)):
    count = 0
    for j in range(i + 1, len(temperatures)):
    
        if temperatures[j] > temperatures[i]:
            break
    else:
        count = 0
    result.append(count)
print(result)