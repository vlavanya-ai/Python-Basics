s = "hello123world456"
num = 0
total = 0
for i in s:
    if '0' <= i <= '9':
        num = num * 10 + ord(i) - ord('0')
    else:
        if num != 0:
            total += num
            num = 0
if num != 0:
    total += num

print("Sum:", total)