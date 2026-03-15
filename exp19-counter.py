with open("/home/verso/dev/python/pspp/data.txt", "r") as file:
    word_count = 0
    for line in file:
        words = line.split()
        word_count += len(words)

print(f"The number of words in the file: {word_count}")
