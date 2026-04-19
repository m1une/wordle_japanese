import flet as ft

from control import Controller
from model import GameModel
from view import ViewManager


def main(page: ft.Page):
    # controller = Controller(GameModel("ぷろぐらむ", "プログラム"))
    controller = Controller(GameModel())
    manager = ViewManager(page, controller.on_keyboard, controller.on_input_hiragana)
    controller.set_view_manager(manager)


ft.app(target=main)
