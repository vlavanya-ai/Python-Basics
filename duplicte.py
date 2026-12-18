original_set = {2,3,4,2,5,6,7,7}
uniqe_set =set()
for item in original_set:
    if item not in uniqe_set:
        uniqe_set.add(item)
print(uniqe_set)