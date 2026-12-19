input_list = ["123", "456", "789", "321"]
output_list = []
i = 0
while i < len(input_list):
    even = int(input_list[i]) * 2
    even = str(even)
    s = input_list[i + 1]
    rev = ""
    for j in s:
        rev = j + rev

    result = even + rev

    if len(result) > 6:
        result = result[-6:]
    output_list.append(result)
    i += 2
print(output_list)