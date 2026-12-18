text = "The quick brown fox jumps over the lazy dog"
letters = set()
for char in text:
    char = char.lower()
    if char >= 'a' and char <= 'z':
        letters.add(char)
if len(letters) == 26:
    print("Pangram")
else:
    print("Not a Pangram")