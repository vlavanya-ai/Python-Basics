text = "python programming"
vowels = {'a','e','i','o','u'}
present_vowels = set()
for char in text:
    if char in vowels:
        present_vowels.add(char)
print("vowels characters:",present_vowels)