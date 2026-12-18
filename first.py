numbers = [1,2,2,3,4,4,5]
seen = set()
for num in numbers:
    if num in seen:
        print("first repeated element is:",num)
        break
    else:
        seen.add(num)