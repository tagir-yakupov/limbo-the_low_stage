from game_objects import Wall, Thorns, SCREEN_WIDTH, SCREEN_HEIGHT


class MazeGenerator:
    def __init__(self):
        self.levels = []
        self.thorns_by_level = []
        self.create_levels()

    def create_levels(self):
        """Создание уровней лабиринта"""

        level1 = [
            Wall(50, 50, SCREEN_WIDTH - 50, 50, 20),
            Wall(50, SCREEN_HEIGHT - 50, SCREEN_WIDTH - 50, SCREEN_HEIGHT - 50, 20),
            Wall(50, 50, 50, SCREEN_HEIGHT - 50, 20),
            Wall(SCREEN_WIDTH - 50, 50, SCREEN_WIDTH - 50, SCREEN_HEIGHT - 50, 20),

            Wall(200, 100, 200, 400, 15),
            Wall(400, 200, 400, 500, 15),
            Wall(600, 100, 600, 300, 15),
        ]

        level2 = [
            Wall(50, 50, SCREEN_WIDTH - 50, 50, 20),
            Wall(50, SCREEN_HEIGHT - 50, SCREEN_WIDTH - 50, SCREEN_HEIGHT - 50, 20),
            Wall(50, 50, 50, SCREEN_HEIGHT - 50, 20),
            Wall(SCREEN_WIDTH - 50, 50, SCREEN_WIDTH - 50, SCREEN_HEIGHT - 50, 20),

            Wall(200, 100, 500, 100, 12),
            Wall(500, 100, 500, 300, 12),
            Wall(300, 300, 600, 300, 12),
            Wall(300, 300, 300, 500, 12),
            Wall(100, 400, 400, 400, 12),
        ]

        level3 = [
            Wall(50, 50, SCREEN_WIDTH - 50, 50, 20),
            Wall(50, SCREEN_HEIGHT - 50, SCREEN_WIDTH - 50, SCREEN_HEIGHT - 50, 20),
            Wall(50, 50, 50, SCREEN_HEIGHT - 50, 20),
            Wall(SCREEN_WIDTH - 50, 50, SCREEN_WIDTH - 50, SCREEN_HEIGHT - 50, 20),

            Wall(150, 100, 150, 500, 10),
            Wall(150, 500, 650, 500, 10),
            Wall(300, 150, 300, 350, 10),
            Wall(450, 250, 450, 450, 10),
            Wall(600, 150, 600, 400, 10),
            Wall(150, 100, 400, 100, 10),
            Wall(500, 200, 700, 200, 10),
        ]

        level4 = [
            Wall(50, 50, SCREEN_WIDTH - 50, 50, 20),
            Wall(50, SCREEN_HEIGHT - 50, SCREEN_WIDTH - 50, SCREEN_HEIGHT - 50, 20),
            Wall(50, 50, 50, SCREEN_HEIGHT - 50, 20),
            Wall(SCREEN_WIDTH - 50, 50, SCREEN_WIDTH - 50, SCREEN_HEIGHT - 50, 20),
            Wall(150, 100, 700, 100, 10),
            Wall(700, 100, 700, 500, 10),
            Wall(100, 500, 400, 500, 10),
            Wall(150, 100, 100, 500, 10),
            Wall(150, 200, 700, 200, 10),
            Wall(100, 300, 250, 300, 10),
            Wall(350, 300, 550, 300, 10),
            Wall(650, 300, 700, 300, 10),
            Wall(100, 400, 450, 400, 10),
            Wall(550, 400, 700, 400, 10),
            Wall(200, 250, 200, 500, 10),
            Wall(400, 100, 400, 350, 10),
            Wall(600, 100, 600, 250, 10),
            Wall(600, 350, 600, 500, 10),
        ]

        level5 = [
            Wall(0, 0, 0, SCREEN_HEIGHT, 100),
            Wall(0, 0, SCREEN_WIDTH, 0, 100),
            Wall(0, SCREEN_HEIGHT, SCREEN_WIDTH, SCREEN_HEIGHT, 100),
            Wall(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_WIDTH, 0, 100),
            Wall(150, 100, 150, 500, 20),
            Wall(650, 100, 650, 500, 20),
            Wall(150, 100, 650, 100, 20),
            Wall(200, 500, 650, 500, 20)
        ]

        level6 = [
            Wall(0, 0, 0, SCREEN_HEIGHT, 100),
            Wall(0, 0, SCREEN_WIDTH, 0, 100),
            Wall(0, SCREEN_HEIGHT, SCREEN_WIDTH, SCREEN_HEIGHT, 100),
            Wall(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_WIDTH, 0, 100),
            Wall(100, 150, 700, 150, 25),
            Wall(100, 150, 100, 450, 25),
            Wall(100, 450, 700, 450, 25),
            Wall(700, 450, 700, 250, 25),
            Wall(700, 250, 300, 250, 25),
        ]

        self.levels = [level1, level2, level3, level4, level5, level6]
        thorns1 = [
            Thorns(300, 600, 40, 40),
            Thorns(700, 200, 40, 40),
            Thorns(500, 700, 40, 40),
            Thorns(350, 700, 40, 40),
            Thorns(750, 250, 60, 60)
        ]

        thorns2 = [
            Thorns(300, 600, 40, 40),
            Thorns(700, 150, 40, 40),
            Thorns(150, 200, 40, 40),
            Thorns(600, 450, 40, 40),
        ]

        thorns3 = [
            Thorns(400, 600, 40, 40),
            Thorns(750, 300, 40, 40),
            Thorns(200, 300, 40, 40),
            Thorns(600, 700, 40, 40),
            Thorns(400, 200, 30, 30)
        ]

        thorns4 = [
            Thorns(400, 600, 40, 40),
            Thorns(800, 300, 40, 40),
            Thorns(250, 200, 40, 40),
            Thorns(650, 450, 40, 40),
            Thorns(350, 350, 40, 40),
        ]

        thorns5 = [
            Thorns(400, 300, 40, 40),
            Thorns(600, 300, 40, 40),
            Thorns(400, 200, 40, 40),
            Thorns(600, 200, 40, 40),
            Thorns(250, 140, 30, 30)
        ]

        thorns6 = [
            Thorns(400, 350, 40, 40),
            Thorns(600, 350, 40, 40),
            Thorns(400, 250, 40, 40),
            Thorns(600, 250, 40, 40),
            Thorns(200, 300, 40, 40),
            Thorns(800, 300, 40, 40),
        ]

        self.thorns_by_level = [thorns1, thorns2, thorns3, thorns4, thorns5, thorns6]

    def get_level(self, level_index):
        """Получить уровень по индексу"""
        if 0 <= level_index < len(self.levels):
            return self.levels[level_index]
        return self.levels[0]

    def get_thorns(self, level_index):
        """Получить шипы для уровня по индексу"""
        if 0 <= level_index < len(self.thorns_by_level):
            return self.thorns_by_level[level_index]
        return []