input_list = ["123", "4567", "890", "12345"]
output_list = []
for i in range(len(input_list)):
    s = input_list[i]
    count = 0
    for j in s:
        count += 1
    if i % 2 == 0:
        result = s + str(count)
    else:
        result = str(count) + s
    if len(result) > 5:
        result = result[:5]
    output_list.append(result)
print(output_list)