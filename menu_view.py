import arcade
from limbo_game import Limbo

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 800


class MenuView(arcade.View):
    """Стартовое меню игры"""

    def __init__(self):
        super().__init__()
        self.background_color = arcade.color.DARK_SLATE_GRAY

    def on_show(self):
        arcade.set_background_color(self.background_color)

    def on_draw(self):
        self.clear()
        arcade.draw_text("THE LIMBO: LOW STAGE",
                         SCREEN_WIDTH // 2,
                         SCREEN_HEIGHT - 150,
                         arcade.color.GOLD,
                         font_size=50,
                         anchor_x="center",
                         bold=True)

        arcade.draw_text("Нажмите SPACE для начала игры",
                         SCREEN_WIDTH // 2,
                         SCREEN_HEIGHT // 2,
                         arcade.color.WHITE,
                         font_size=30,
                         anchor_x="center")

        arcade.draw_text("Управление:",
                         SCREEN_WIDTH // 2,
                         SCREEN_HEIGHT // 2 - 100,
                         arcade.color.LIGHT_GRAY,
                         font_size=25,
                         anchor_x="center")

        arcade.draw_text("WASD/Стрелки - движение",
                         SCREEN_WIDTH // 2,
                         SCREEN_HEIGHT // 2 - 140,
                         arcade.color.LIGHT_GRAY,
                         font_size=20,
                         anchor_x="center")

        arcade.draw_text("1-6 - выбор уровня, R - перезапуск",
                         SCREEN_WIDTH // 2,
                         SCREEN_HEIGHT // 2 - 170,
                         arcade.color.LIGHT_GRAY,
                         font_size=20,
                         anchor_x="center")

        arcade.draw_text("ESC - пауза, N/P - след./пред. уровень",
                         SCREEN_WIDTH // 2,
                         SCREEN_HEIGHT // 2 - 200,
                         arcade.color.LIGHT_GRAY,
                         font_size=20,
                         anchor_x="center")

        try:
            from game_records import GameRecords
            records = GameRecords.load_records()
            if records["records"]:
                arcade.draw_text("Лучший рекорд:",
                                 SCREEN_WIDTH // 2,
                                 SCREEN_HEIGHT // 2 - 250,
                                 arcade.color.LIGHT_GREEN,
                                 font_size=22,
                                 anchor_x="center")

                best_record = records["records"][0]
                arcade.draw_text(f"{best_record['player_name']}: {best_record['score']} очков",
                                 SCREEN_WIDTH // 2,
                                 SCREEN_HEIGHT // 2 - 280,
                                 arcade.color.LIGHT_YELLOW,
                                 font_size=18,
                                 anchor_x="center")
        except:
            pass

    def on_key_press(self, key, modifiers):
        if key == arcade.key.SPACE:
            game_view = Limbo()
            game_view.setup()
            self.window.show_view(game_view)