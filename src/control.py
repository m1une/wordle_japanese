import datetime
import time

import flet as ft

from config import roman_hiragana_dict, roman_prefixes, trials, gojuon_dict, similar_hiraganas
from model import GameModel, SquareColor
from view import ViewManager

answer_length = 5


class Controller:
    def __init__(self, model: GameModel):
        self.input_hiragana = ""
        self.input_roman = ""

        self.tried = 0
        self.input_count = 0

        self.view_manager = None
        self.model = model

        self.accept_input = True

        self.start_time = datetime.datetime.now()

    def reset(self):
        self.input_hiragana = ""
        self.input_roman = ""
        self.tried = 0
        self.input_count = 0

    def set_view_manager(self, view_manager: ViewManager):
        self.view_manager = view_manager

    def on_input_hiragana(self, c):
        if self.accept_input is False:
            return
        if len(c) != 1:
            return
        if self.input_count == answer_length:
            return
        self.view_manager.set_char(self.tried, self.input_count, c)
        self.input_roman = ""
        self.input_hiragana += c
        self.input_count += 1
        if self.input_count == answer_length:
            self.on_keyboard(ft.KeyboardEvent(key="Enter", shift=False, ctrl=False, alt=False, meta=False), True)

    def on_keyboard(self, event: ft.KeyboardEvent, erase_if_invalid=False):
        if self.accept_input is False:
            return
        if event.key == "Enter":
            # もし文字数が足りていない場合
            if self.input_count < answer_length:
                return
            # 語が存在しているか
            is_valid, midashi = self.model.is_valid_word(self.input_hiragana)
            if is_valid:
                # 答え合わせ
                result, win = self.model.check_word(self.input_hiragana)
                for i in range(answer_length):
                    self.view_manager.set_color(self.tried, i, result[i])
                    # 赤のときは他の文字も赤になる可能性がある
                    if result[i].priority() == 1 and self.input_hiragana[i] in similar_hiraganas:
                        for hiragana in similar_hiraganas[self.input_hiragana[i]]:
                            gi, gj = gojuon_dict[hiragana]
                            if result[i].priority() > self.model.gojuon_state[gi][gj].priority():
                                self.model.gojuon_state[gi][gj] = result[i]
                                self.view_manager.set_gojuon_color(gi, gj, result[i])

                    gi, gj = gojuon_dict[self.input_hiragana[i]]
                    if result[i].priority() > self.model.gojuon_state[gi][gj].priority():
                        self.model.gojuon_state[gi][gj] = result[i]
                        self.view_manager.set_gojuon_color(gi, gj, result[i])

                self.view_manager.set_midashi(self.tried, midashi)
                self.tried += 1

                if win:
                    self.accept_input = False
                    spendtime = datetime.datetime.now() - self.start_time
                    spendtime = spendtime.seconds
                    self.view_manager.open_win_dialog(self.tried, spendtime)
                elif self.tried == trials:
                    self.accept_input = False
                    self.view_manager.open_lose_dialog(self.model.answer_word, self.model.answer_word_midashi)

                self.input_hiragana = ""
                self.input_roman = ""
                self.input_count = 0
            else:
                if erase_if_invalid:
                    self.accept_input = False
                    for i in range(answer_length):
                        self.view_manager.set_color(self.tried, i, SquareColor.GREY)
                    time.sleep(1)
                    self.accept_input = True
                    while self.input_count > 0:
                        self.on_keyboard(
                            ft.KeyboardEvent(key="Backspace", shift=False, ctrl=False, alt=False, meta=False))
                else:
                    for i in range(answer_length):
                        self.view_manager.set_color(self.tried, i, SquareColor.GREY)

        elif event.key == "Backspace":
            # 入力なし
            if self.input_count == 0 and len(self.input_roman) == 0:
                return
            # ローマ字あり
            elif len(self.input_roman) > 0:
                self.input_roman = self.input_roman[:-1]
                self.view_manager.set_char(self.tried, self.input_count, self.input_roman)
                if len(self.input_roman) == 0:
                    self.view_manager.set_color(self.tried, self.input_count, SquareColor.NONE)
            # ローマ字なし
            elif len(self.input_hiragana) > 0:
                self.input_hiragana = self.input_hiragana[:-1]
                self.input_count -= 1
                self.view_manager.remove_char(self.tried, self.input_count)
                self.view_manager.set_color(self.tried, self.input_count, SquareColor.NONE)
        else:
            if self.input_count == answer_length:
                return
            # print(self.tried)
            key = event.key.lower()
            self.input_roman += key
            # print(self.input_roman)
            # print(self.input_hiragana)
            # 変換可能
            if self.input_roman in roman_hiragana_dict:
                hiragana = roman_hiragana_dict[self.input_roman]
                self.input_roman = ""
                for c in hiragana:
                    if self.input_count < answer_length:
                        self.view_manager.set_char(self.tried, self.input_count, c)
                        self.input_hiragana += c
                        self.input_count += 1
            else:
                # prefixでないとき
                if self.input_roman not in roman_prefixes:
                    while self.input_roman not in roman_prefixes:
                        if len(self.input_roman) == 2 and self.input_roman[0] == self.input_roman[1]:
                            self.input_roman = self.input_roman[1:]
                            self.view_manager.set_char(self.tried, self.input_count, "っ")
                            self.input_hiragana += "っ"
                            self.input_count += 1
                            break
                        self.input_roman = self.input_roman[1:]
                        if len(self.input_roman) == 0:
                            break

                self.view_manager.set_char(self.tried, self.input_count, self.input_roman)
