import arcade
from game_records import GameRecords

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 800


class NameInputView(arcade.View):
    """Окно для ввода имени игрока после завершения игры"""

    def __init__(self, total_targets_collected, total_targets_possible, score, level, game_time):
        super().__init__()
        self.total_targets_collected = total_targets_collected
        self.total_targets_possible = total_targets_possible
        self.score = score
        self.level = level
        self.game_time = game_time
        self.player_name = ""
        self.background_color = arcade.color.DARK_SLATE_GRAY
        self.message = "Введите ваше имя (3-10 символов):"

    def on_show(self):
        arcade.set_background_color(self.background_color)

    def on_draw(self):
        self.clear()

        arcade.draw_text("НОВЫЙ РЕКОРД!",
                         SCREEN_WIDTH // 2,
                         SCREEN_HEIGHT - 150,
                         arcade.color.GOLD,
                         font_size=50,
                         anchor_x="center",
                         bold=True)

        arcade.draw_text(f"Собрано целей: {self.total_targets_collected}/{self.total_targets_possible}",
                         SCREEN_WIDTH // 2,
                         SCREEN_HEIGHT // 2 + 100,
                         arcade.color.WHITE,
                         font_size=35,
                         anchor_x="center")

        percentage = (
                    self.total_targets_collected / self.total_targets_possible * 100) if self.total_targets_possible > 0 else 0
        arcade.draw_text(f"Процент: {percentage:.1f}%",
                         SCREEN_WIDTH // 2,
                         SCREEN_HEIGHT // 2 + 50,
                         arcade.color.LIGHT_BLUE,
                         font_size=30,
                         anchor_x="center")

        arcade.draw_text(self.message,
                         SCREEN_WIDTH // 2,
                         SCREEN_HEIGHT // 2 - 20,
                         arcade.color.WHITE,
                         font_size=30,
                         anchor_x="center")

        arcade.draw_text(self.player_name + "_",
                         SCREEN_WIDTH // 2,
                         SCREEN_HEIGHT // 2 - 70,
                         arcade.color.LIGHT_YELLOW,
                         font_size=40,
                         anchor_x="center")

        arcade.draw_text("Нажмите ENTER для сохранения",
                         SCREEN_WIDTH // 2,
                         100,
                         arcade.color.LIGHT_GRAY,
                         font_size=20,
                         anchor_x="center")

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ENTER:
            if len(self.player_name) >= 3:
                # Сохраняем рекорд
                percentage = (
                            self.total_targets_collected / self.total_targets_possible * 100) if self.total_targets_possible > 0 else 0
                from game_records import GameRecords
                GameRecords.add_record(
                    self.player_name,
                    self.score,
                    percentage,
                    self.level,
                    self.game_time
                )

                from final_view import FinalView
                final_view = FinalView(
                    self.total_targets_collected,
                    self.total_targets_possible,
                    self.score,
                    self.player_name
                )
                self.window.show_view(final_view)

        elif key == arcade.key.BACKSPACE:
            if len(self.player_name) > 0:
                self.player_name = self.player_name[:-1]

        elif key == arcade.key.ESCAPE:
            from final_view import FinalView
            final_view = FinalView(
                self.total_targets_collected,
                self.total_targets_possible,
                self.score,
                ""
            )
            self.window.show_view(final_view)

    def on_key_release(self, symbol: int, modifiers: int):
        if 32 <= symbol <= 126 and len(self.player_name) < 10:
            char = chr(symbol)
            if char.isalnum() or char in "_-":
                self.player_name += char