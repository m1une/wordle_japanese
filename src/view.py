import flet as ft

from config import answer_length, trials, gojuon_table
from model import SquareColor


class ViewManager:
    def __init__(self, page: ft.Page, key_event, click_event):
        self.page = page
        page.title = "Japanese Wordle"
        page.vertical_alignment = "center"
        page.theme = ft.Theme(color_scheme_seed=ft.Colors.INDIGO)
        page.bgcolor = ft.Colors.BLUE_GREY_100
        page.on_keyboard_event = key_event
        page.window.height = 1000
        page.window.width = 800

        self.trials = trials
        for _ in range(trials):
            page.add(self.create_square_row())

        page.add(self.create_gojuon_table(click_event))

    def reset(self):
        for i in range(trials):
            for j in range(answer_length):
                self.remove_char(i, j)
                self.set_color(i, j, SquareColor.NONE)

    def set_midashi(self, i, midashi):
        row: ft.Control = self.page.controls[i]
        text: ft.Text = row.controls[answer_length]
        text.value = midashi
        text.update()

    def set_char(self, i, j, char):
        row: ft.Control = self.page.controls[i]
        container: ft.Container = row.controls[j]
        stack: ft.Stack = container.content

        for i in range(2):
            text = stack.controls[i]
            text.value = char
            text.update()

    def remove_char(self, i, j):
        self.set_char(i, j, "")

    def set_color(self, i, j, color: SquareColor):
        row: ft.Control = self.page.controls[i]
        container: ft.Container = row.controls[j]
        container.bgcolor = color.value
        container.update()

    def set_gojuon_color(self, i, j, color: SquareColor):
        container: ft.Container = self.page.controls[trials]
        tablecontainer: ft.Container = container.content
        table: ft.GridView = tablecontainer.content
        cell = table.controls[i * 17 + j]
        cell.bgcolor = color.value
        cell.update()

    def open_win_dialog(self, trials, spent_time):
        spent_min = str(spent_time // 60)
        if len(spent_min) == 1:
            spent_min = "0" + spent_min
        spent_sec = str(spent_time % 60)
        if len(spent_sec) == 1:
            spent_sec = "0" + spent_sec
        dialog = ft.AlertDialog(
            bgcolor=ft.Colors.BLUE_GREY_100,
            title=ft.Text("You won!!!!!!", color=ft.Colors.DEEP_ORANGE_ACCENT),
            content=ft.Text(f"trials: {trials}\ntime spent: {spent_min}:{spent_sec}", color=ft.Colors.BLACK),
        )
        self.page.open(dialog)

    def open_lose_dialog(self, answer_word, answer_word_midashi):
        dialog = ft.AlertDialog(
            bgcolor=ft.Colors.BLUE_GREY_100,
            title=ft.Text("You lose......", color=ft.Colors.BLUE),
            content=ft.Text(f"answer: {answer_word_midashi}({answer_word})", color=ft.Colors.BLACK),
        )
        self.page.open(dialog)

    def create_square_row(self):
        row = ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
        )

        for _ in range(answer_length):
            row.controls.append(self.create_container())
        row.controls.append(ft.Text(width=300, size=20, color=ft.Colors.BLACK))
        return row

    def create_container(self):
        return ft.Container(
            ft.Stack(
                [
                    ft.Text(
                        weight=ft.FontWeight.W_900,
                        size=40,
                        style=ft.TextStyle(
                            foreground=ft.Paint(
                                color=ft.Colors.BLACK,
                                stroke_width=2,
                                stroke_join=ft.StrokeJoin.ROUND,
                                style=ft.PaintingStyle.STROKE,
                            ),
                        ),
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Text(
                        weight=ft.FontWeight.W_900,
                        size=40,
                        color=ft.Colors.WHITE,
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
                height=50,
                width=50,
                alignment=ft.alignment.center,
            ),
            bgcolor=ft.Colors.BLACK12,
            padding=5,
        )

    def create_gojuon_table(self, click_event):
        table = ft.GridView(
            runs_count=17,
            spacing=10,
            width=700,
        )

        for i in range(5):
            for j in range(17):
                table.controls.append(self.create_gojuon_cell(i, j, click_event))

        tablecontainer = ft.Container(
            content=table,
            width=700,
            alignment=ft.alignment.center,
            padding=5,
            bgcolor=ft.Colors.BLUE_GREY_100,
            scale=ft.Scale(1.0),
            border=ft.border.all(2, ft.Colors.BLACK)
        )

        return ft.Container(
            content=tablecontainer,
            alignment=ft.alignment.center,
            padding=5,
            bgcolor=ft.Colors.BLUE_GREY_100,
        )

    def create_gojuon_cell(self, i, j, click_event):
        text = ft.Text(
            size=15,
            value=gojuon_table[i][j],
            text_align=ft.TextAlign.CENTER,
            color=ft.Colors.BLACK
        )
        if gojuon_table[i][j] == "":
            return ft.Container(
                content=text,
                bgcolor=ft.Colors.BLUE_GREY_100,
                padding=5
            )
        else:
            return ft.Container(
                content=text,
                bgcolor=ft.Colors.BLACK12,
                padding=5,
                on_click=lambda e: click_event(gojuon_table[i][j])
            )
