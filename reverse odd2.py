input_list = ["12345", "67890", "45678", "13579"]
output_list = []
i = 0
while i < len(input_list):
    s1 = input_list[i]
    s2 = input_list[i + 1]
    rev = ""
    for j in s2:
        rev = j + rev
    total = int(s1) + int(rev)
    result = str(total)
    if len(result) > 5:
        result = result[:5]
    output_list.append(result)
    i += 2
print(output_list)