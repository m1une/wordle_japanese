def count(filename):
    word_count = set()
    with open(filename, "r") as file:
        for line in file.readlines():
            word = line[0:5]
            print(word)
            word_count.add(word)

    return len(word_count)


print(count("resources/words.txt"))
