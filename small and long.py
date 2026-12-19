s = "welcometojava"
small = s[0:3]
large = s[0:3]
for i in range(1, len(s) - 2):
    sub = s[i:i+3]
    if sub < small:
        small = sub

    if sub > large:
        large = sub
print("Smallest:", small)
print("Largest:", large)