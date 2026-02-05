import arcade
import game

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 800
SCREEN_TITLE = "The Limbo: low stage"


class MainMenu(arcade.View):
    """Простое начальное меню"""

    def __init__(self):
        super().__init__()
        self.texture = arcade.load_texture("images/start_forest.jpg")

    def on_draw(self):
        """Отрисовка меню"""
        self.clear()
        arcade.draw_texture_rect(self.texture,
                                 arcade.rect.XYWH(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, SCREEN_WIDTH,
                                                  SCREEN_HEIGHT))

        arcade.draw_text("THE LIMBO",
                         SCREEN_WIDTH / 2,
                         SCREEN_HEIGHT / 2 + 100,
                         arcade.color.GOLD,
                         font_size=60,
                         anchor_x="center",
                         bold=True)

        arcade.draw_text("Low Stage",
                         SCREEN_WIDTH / 2,
                         SCREEN_HEIGHT / 2 + 50,
                         arcade.color.LIGHT_GRAY,
                         font_size=30,
                         anchor_x="center")

        arcade.draw_text("Начать игру",
                         SCREEN_WIDTH / 2,
                         SCREEN_HEIGHT / 2 - 50,
                         arcade.color.WHITE,
                         font_size=40,
                         anchor_x="center",
                         anchor_y="center")

        arcade.draw_text("Об игре",
                         SCREEN_WIDTH / 2,
                         SCREEN_HEIGHT / 2 - 250,
                         arcade.color.LIGHT_GRAY,
                         font_size=40,
                         anchor_x="center")

        arcade.draw_text("Разработано с использованием Arcade Python",
                         SCREEN_WIDTH / 2,
                         50,
                         arcade.color.LIGHT_GRAY,
                         font_size=16,
                         anchor_x="center")

    def on_mouse_press(self, x, y, button, modifiers):
        """Обработка клика"""
        # Кнопка "Начать игру"
        text_x = SCREEN_WIDTH / 2
        text_y = SCREEN_HEIGHT / 2 - 50
        text_width = 200
        text_height = 40
        if (text_x - text_width / 2 <= x <= text_x + text_width / 2 and
                text_y - text_height / 2 <= y <= text_y + text_height / 2):
            game_view = game.Limbo()
            game_view.setup()
            self.window.show_view(game_view)

        info_text_x = SCREEN_WIDTH / 2
        info_text_y = SCREEN_HEIGHT / 2 - 250
        info_text_width = 200
        info_text_height = 40
        if (info_text_x - info_text_width / 2 <= x <= info_text_x + info_text_width / 2 and
                info_text_y - info_text_height / 2 <= y <= info_text_y + info_text_height / 2):
            info_view = GameInfoView(self)
            self.window.show_view(info_view)

    def on_key_press(self, key, modifiers):
        """Обработка клавиш"""
        if key == arcade.key.ENTER or key == arcade.key.SPACE:
            game_view = game.Limbo()
            game_view.setup()
            self.window.show_view(game_view)


class GameInfoView(arcade.View):
    """Отдельное окно с информацией об игре"""

    def __init__(self, menu_view):
        super().__init__()
        self.menu_view = menu_view
        self.texture = arcade.load_texture("images/start_forest.jpg")
        self.info_sections = [
            "THE LIMBO: Low Stage",
            "",
            "",
            "ЦЕЛЬ ИГРЫ:",
            "• Собрать все красные цели на каждом уровне",
            "• Избегать антагонистов, которые преследуют вас",
            "• Не касаться шипов - они сбросят уровень",
            "• Пройти все 6 уровней, чтобы победить",
            "",
            "",
            "",
            "УПРАВЛЕНИЕ:",
            "",
            "• WASD или стрелки - движение",
            "• 1-6 - выбор уровня",
            "• N - следующий уровень",
            "• P - предыдущий уровень",
            "• R - перезапуск уровня",
            "• ESC - выход в меню",
            "Желаю удачи",
        ]

    def on_draw(self):
        """Отрисовка окна информации"""
        self.clear()

        # Фон
        arcade.draw_texture_rect(self.texture,
                                 arcade.rect.XYWH(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, SCREEN_WIDTH,
                                                  SCREEN_HEIGHT))

        arcade.draw_text("ИНФОРМАЦИЯ ОБ ИГРЕ",
                         SCREEN_WIDTH / 2,
                         SCREEN_HEIGHT - 100,
                         arcade.color.GOLD,
                         font_size=30,
                         anchor_x="center",
                         bold=True)

        # Линия под заголовком
        arcade.draw_line(
            SCREEN_WIDTH / 2 - 250,
            SCREEN_HEIGHT - 130,
            SCREEN_WIDTH / 2 + 250,
            SCREEN_HEIGHT - 130,
            arcade.color.GOLD,
            3
        )

        # Текст информации
        y_pos = SCREEN_HEIGHT - 180
        for line in self.info_sections:
            # Определяем цвет и размер шрифта
            if line == "THE LIMBO: Low Stage":
                color = arcade.color.GOLD
                font_size = 36
            elif line in ["ЦЕЛЬ ИГРЫ:", "УПРАВЛЕНИЕ:"]:
                color = arcade.color.LIGHT_BLUE
                font_size = 28
            else:
                color = arcade.color.WHITE
                font_size = 22

            arcade.draw_text(line,
                             SCREEN_WIDTH / 2,
                             y_pos,
                             color,
                             font_size=font_size,
                             anchor_x="center")

            if line == "":
                y_pos -= 10
            else:
                y_pos -= 30
        arcade.draw_text("Нажмите ESC для возврата в меню",
                         SCREEN_WIDTH / 2,
                         80,
                         arcade.color.LIGHT_YELLOW,
                         font_size=24,
                         anchor_x="center")

        arcade.draw_text("Или кликните в любом месте",
                         SCREEN_WIDTH / 2,
                         50,
                         arcade.color.LIGHT_GRAY,
                         font_size=20,
                         anchor_x="center")

    def on_mouse_press(self, x, y, button, modifiers):
        """Клик в любом месте возвращает в меню"""
        self.window.show_view(self.menu_view)

    def on_key_press(self, key, modifiers):
        """Обработка клавиш"""
        if key == arcade.key.ESCAPE:
            self.window.show_view(self.menu_view)


def main():
    window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE, resizable=True)
    menu_view = MainMenu()
    window.show_view(menu_view)
    arcade.run()


if __name__ == "__main__":
    main()