voicedpoint_dict = {
    "が": "か",
    "ぎ": "き",
    "ぐ": "く",
    "げ": "け",
    "ご": "こ",
    "ざ": "さ",
    "じ": "し",
    "ず": "す",
    "ぜ": "せ",
    "ぞ": "そ",
    "だ": "た",
    "ぢ": "ち",
    "づ": "つ",
    "で": "て",
    "ど": "と",
    "ば": "は",
    "び": "ひ",
    "ぶ": "ふ",
    "べ": "へ",
    "ぼ": "ほ",
    "ぱ": "は",
    "ぴ": "ひ",
    "ぷ": "ふ",
    "ぺ": "へ",
    "ぽ": "ほ",
    "ぁ": "あ",
    "ぃ": "い",
    "ぅ": "う",
    "ぇ": "え",
    "ぉ": "お",
    "ゃ": "や",
    "ゅ": "ゆ",
    "ょ": "よ",
    "っ": "つ",
}

similar_hiraganas = {}

for key, value in voicedpoint_dict.items():
    if value not in similar_hiraganas:
        similar_hiraganas[value] = []
    if key not in similar_hiraganas[value]:
        similar_hiraganas[value].append(key)
    if key not in similar_hiraganas:
        similar_hiraganas[key] = []
    if value not in similar_hiraganas[key]:
        similar_hiraganas[key].append(value)

for key1, value1 in voicedpoint_dict.items():
    for key2, value2 in voicedpoint_dict.items():
        if key1 == key2:
            continue
        if voicedpoint_dict[key1] == voicedpoint_dict[key2]:
            if key1 not in similar_hiraganas:
                similar_hiraganas[key1] = []
            if key2 not in similar_hiraganas[key1]:
                similar_hiraganas[key1].append(key2)
            if key2 not in similar_hiraganas:
                similar_hiraganas[key2] = []
            if key1 not in similar_hiraganas[key2]:
                similar_hiraganas[key2].append(key1)
