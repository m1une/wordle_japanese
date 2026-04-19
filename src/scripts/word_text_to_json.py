import json

input = "resources/words.txt"

dict = {}

with open(input, 'r') as file:
    for line in file.readlines():
        word = line.split("｜")
        if word[0] not in dict:
            dict[word[0]] = [word[1].strip(), ]
        else:
            dict[word[0]].append(word[1].strip())

print(dict)

json.dump(dict, open("resources/words.json", "w"), ensure_ascii=False, indent=4)
