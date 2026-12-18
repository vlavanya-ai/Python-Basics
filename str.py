from email import charset


text = "hello"
uniqe_items = set(text)
for char in text:
    if char in uniqe_items:
        uniqe_items.add(char)
print("uniqe characters:",uniqe_items)