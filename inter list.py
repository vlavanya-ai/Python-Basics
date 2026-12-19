arr1 = ["a", "b", "c"]
arr2 = ["1", "2", "3", "4"]
result = []
i = 0
while i < len(arr1) and i < len(arr2):
    result.append(arr1[i])
    result.append(arr2[i])
    i += 1
while i < len(arr1):
    result.append(arr1[i])
    i += 1
while i < len(arr2):
    result.append(arr2[i])
    i += 1
print(result)