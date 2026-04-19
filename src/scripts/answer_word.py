import json

words = json.load(open("../../resources/words.json", "r", encoding="utf-8"))

ans_words = {}

for word in words:
    midashi_list = words[word]
    is_ok = True
    for midashi in midashi_list:
        if "ー" in midashi:
            is_ok = False
            break

    if is_ok:
        ans_words[word] = midashi_list

json.dump(ans_words, open("../../resources/answer_word.json", "w", encoding="utf-8"), ensure_ascii=False)
