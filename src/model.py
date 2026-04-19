import json
import random
from enum import Enum

import flet as ft
import requests
from bs4 import BeautifulSoup, ResultSet, Tag

from config import answer_length, voicedpoint_dict


class GameModel:
    def set_answer_word(self, answer_word):
        self.answer_word = answer_word

    def __init__(self, answer_word=None, answer_word_midashi=None):
        if answer_word is None:
            answer_dict = json.load(open("../resources/answer_word.json", "r", encoding="utf-8"))
            random_key = random.choice(list(answer_dict.keys()))

            self.answer_word = random_key
            self.answer_word_midashi = answer_dict[random_key][0]
        else:
            self.answer_word = answer_word
            self.answer_word_midashi = answer_word_midashi

        self.words = json.load(open("../resources/words.json", "r", encoding="utf-8"))
        self.false_word_cache = set()
        self.true_word_cache = {}
        self.gojuon_state = [[SquareColor.GREY for _ in range(17)] for _ in range(5)]

    def is_valid_word(self, word):
        if word in self.words:
            return True, self.words[word][0]
        if word in self.false_word_cache:
            return False, None
        if word in self.true_word_cache:
            return True, self.true_word_cache[word]
        resp = requests.get(f'https://www.weblio.jp/content/{word}')
        if resp.status_code == 200:
            soup = BeautifulSoup(resp.text, "html.parser")
            result_set = soup.select(".midashigo")
            midashi = self.parse_result_set(result_set)
            self.true_word_cache[word] = midashi
            return True, midashi
        else:
            self.false_word_cache.add(word)
            return False, None

    def parse_result_set(self, result_set: ResultSet[Tag]):
        midashi = result_set[0].text
        return midashi

    def remove_voicedpoint(self, char):
        if char in voicedpoint_dict:
            return voicedpoint_dict[char]
        else:
            return char

    def check_word(self, word):
        res = [SquareColor.RED for _ in range(answer_length)]
        win = True

        answer_word_removed_voicedpoint = [self.remove_voicedpoint(char) for char in self.answer_word]
        for i in range(answer_length):
            if word[i] == self.answer_word[i]:
                res[i] = SquareColor.GREEN
            else:
                win = False
                if word[i] in self.answer_word:
                    res[i] = SquareColor.YELLOW
                else:
                    converted_word_char = self.remove_voicedpoint(word[i])
                    if converted_word_char in answer_word_removed_voicedpoint:
                        res[i] = SquareColor.PURPLE

        return res, win


class SquareColor(Enum):
    RED = ft.Colors.RED
    YELLOW = ft.Colors.YELLOW
    NONE = ft.Colors.BLACK12
    GREY = ft.Colors.GREY
    GREEN = ft.Colors.GREEN
    PURPLE = ft.Colors.PURPLE

    def priority(self):
        if self == SquareColor.GREY:
            return 0
        elif self == SquareColor.RED:
            return 1
        elif self == SquareColor.PURPLE:
            return 2
        elif self == SquareColor.YELLOW:
            return 3
        elif self == SquareColor.GREEN:
            return 4
        else:
            return -1
