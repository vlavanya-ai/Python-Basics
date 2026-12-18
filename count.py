def uniqe_words(sentence):
    words = sentence.split()
    uniqe_words = set(words)
    count = 0
    for word in uniqe_words:
        count += 1
    return count
sentence = "swedha is a good girl"
print("uniqe_words:",uniqe_words(sentence))