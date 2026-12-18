set1 = {"python","java","html","sql"}
set2 = {"python","java","c++","json"}
common_items = set()
for items in set1:
    if items in set2:
        common_items.add(items)
print("common words:",common_items)
