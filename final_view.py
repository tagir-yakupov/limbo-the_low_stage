import arcade
from game_records import GameRecords

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 800


class FinalView(arcade.View):
    """Финальное окно с результатами игры и таблицей рекордов"""

    def __init__(self, total_targets_collected, total_targets_possible, score=0, player_name=""):
        super().__init__()
        self.total_targets_collected = total_targets_collected
        self.total_targets_possible = total_targets_possible
        self.score = score
        self.player_name = player_name
        self.background_color = arcade.color.DARK_SLATE_GRAY
        self.records = GameRecords.load_records()
        self.show_records = True

    def on_show(self):
        arcade.set_background_color(self.background_color)

    def on_draw(self):
        self.clear()

        # Заголовок
        arcade.draw_text("ИГРА ЗАВЕРШЕНА!",
                         SCREEN_WIDTH // 2,
                         SCREEN_HEIGHT - 100,
                         arcade.color.GOLD,
                         font_size=50,
                         anchor_x="center",
                         bold=True)

        # Результаты текущей игры
        arcade.draw_text(f"Собрано целей: {self.total_targets_collected}/{self.total_targets_possible}",
                         SCREEN_WIDTH // 2,
                         SCREEN_HEIGHT - 180,
                         arcade.color.WHITE,
                         font_size=35,
                         anchor_x="center")

        percentage = (
                    self.total_targets_collected / self.total_targets_possible * 100) if self.total_targets_possible > 0 else 0
        arcade.draw_text(f"Процент выполнения: {percentage:.1f}%",
                         SCREEN_WIDTH // 2,
                         SCREEN_HEIGHT - 230,
                         arcade.color.LIGHT_BLUE,
                         font_size=30,
                         anchor_x="center")

        # Лучшие рекорды
        arcade.draw_text("ЛУЧШИЕ РЕКОРДЫ:",
                         SCREEN_WIDTH // 2,
                         SCREEN_HEIGHT - 300,
                         arcade.color.GOLD,
                         font_size=30,
                         anchor_x="center",
                         bold=True)

        # Отображаем топ-5 рекордов
        y_pos = SCREEN_HEIGHT - 350
        for i, record in enumerate(self.records["records"][:5]):
            color = arcade.color.GOLD if i == 0 else arcade.color.SILVER if i == 1 else arcade.color.BRONZE if i == 2 else arcade.color.WHITE

            record_text = f"{i + 1}. {record['player_name']}: {record['score']} очков ({record['percentage']:.1f}%)"
            arcade.draw_text(record_text,
                             SCREEN_WIDTH // 2,
                             y_pos,
                             color,
                             font_size=20,
                             anchor_x="center")
            y_pos -= 30

        # Лучшие показатели
        arcade.draw_text(f"Лучший результат: {self.records['best_score']} очков",
                         SCREEN_WIDTH // 2,
                         y_pos - 40,
                         arcade.color.LIGHT_GREEN,
                         font_size=22,
                         anchor_x="center")

        arcade.draw_text(f"Лучший процент: {self.records['best_percentage']:.1f}%",
                         SCREEN_WIDTH // 2,
                         y_pos - 70,
                         arcade.color.LIGHT_GREEN,
                         font_size=22,
                         anchor_x="center")

        # Инструкция
        arcade.draw_text("Нажмите SPACE для новой игры",
                         SCREEN_WIDTH // 2,
                         120,
                         arcade.color.LIGHT_YELLOW,
                         font_size=25,
                         anchor_x="center")

        arcade.draw_text("Нажмите ESC для выхода",
                         SCREEN_WIDTH // 2,
                         80,
                         arcade.color.LIGHT_YELLOW,
                         font_size=20,
                         anchor_x="center")

        # Рисуем собранные цели
        if self.total_targets_collected > 0:
            max_to_display = min(20, self.total_targets_collected)
            for i in range(max_to_display):
                x = 100 + (i % 10) * 80
                y = 200 + (i // 10) * 80
                arcade.draw_circle_filled(x, y, 12, arcade.color.RED)
                arcade.draw_circle_outline(x, y, 12, arcade.color.WHITE, 1)

    def on_key_press(self, key, modifiers):
        # Импортируем Limbo внутри метода, чтобы избежать циклического импорта
        from limbo_game import Limbo

        if key == arcade.key.SPACE:
            # Начинаем новую игру
            game = Limbo()
            game.setup()
            self.window.show_view(game)

        if key == arcade.key.ESCAPE:
            arcade.close_window()