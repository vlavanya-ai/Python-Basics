
setA = {10,20,30,40}
setB = {30,40,50,60}
numbers = set(setA)
updated_numbers = set(setA)
backup = setA.copy()
for num in setA:
    numbers.add(70)
    numbers.update([80,90])
numbers.remove(20)
numbers.pop()
try:
    numbers.remove(100)
except KeyError:
    print("100 is not present in the set")
numbers.discard(100)
print("Updated numbers:", numbers)
print("Number of elements:", len(numbers))
print("Backup copy of setA:", backup)
print("Union:", setA.union(setB))
print("Intersection:", setA.intersection(setB))
print("Difference:", setA.difference(setB))
print("Symmetric Difference:", setA.symmetric_difference(setB))
print("Is setA subset of setB?", setA.issubset(setB))
print("Is setA superset of setB?", setA.issuperset(setB))
print("Are setA and setB disjoint?", setA.isdisjoint(setB))
setA.clear()
print("SetA after clear:", setA)
print("Length of setA:", len(setA))
print("Backup after clearing setA:", backup)
