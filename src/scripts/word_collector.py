import os

from bs4 import BeautifulSoup

dir = "resources/html/"

words = []

for filename in os.listdir(dir):
    if filename.endswith(".html"):
        with open(dir + filename, "r") as file:
            html = file.read()
            soup = BeautifulSoup(html, "html.parser")
            result_set = soup.select(".entry-content > p:not(:first-child)")

            for result in result_set:
                print(result.text, end="\n\n")
                word_list = result.get_text(strip=True, separator="\n").split("\n")
                for word in word_list:
                    words.append(word)

print(words[0])

with open("resources/words.txt", "w") as file:
    for word in words:
        file.write(word + "\n")
