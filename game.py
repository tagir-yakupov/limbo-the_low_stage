import arcade
import random
import math
import time
from game_objects import PlayerSprite, Antagonist, SCREEN_WIDTH, SCREEN_HEIGHT
from maze_generator import MazeGenerator
from final_view import FinalView
from name_input_view import NameInputView
from game_records import GameRecords


class Limbo(arcade.View):
    def __init__(self):
        super().__init__()
        self.w = SCREEN_WIDTH
        self.h = SCREEN_HEIGHT
        self.camera = None
        self.camera_offset_x = 0
        self.player = None
        self.player_sprite = None
        self.walls = []
        self.keys_pressed = set()
        self.wall_generator = MazeGenerator()
        self.current_level = 0
        self.total_levels = len(self.wall_generator.levels)
        self.targets = []
        self.thorns = []
        self.score = 0
        self.target_count = 8
        self.level_score = 0
        self.world_camera = arcade.camera.Camera2D()
        self.gui_camera = arcade.camera.Camera2D()
        self.tile_map = None
        self.antagonist = None
        self.antagonist2 = None
        self.antagonist_active = True
        self.antagonist_speed = 150
        self.texture = arcade.load_texture("images/start_forest.jpg")
        self.all_sprites = arcade.SpriteList()
        self.total_targets_collected = 0
        self.total_targets_possible = 8 * len(self.wall_generator.levels)
        self.start_time = time.time()
        self.game_time = 0

    def setup(self, level=0):
        self.current_level = level
        self.level_score = 0
        self.start_time = time.time()

        if level == 0:
            player_x, player_y = 100, 100
        elif level % 2 == 0:
            player_x, player_y = 100, 100
        elif level == 4:
            player_x, player_y = 200, 200
        elif level == 7:
            player_x, player_y = 40, 20
        else:
            player_x, player_y = SCREEN_WIDTH - 100, SCREEN_HEIGHT - 100

        # Создаем спрайт игрока
        if not self.player_sprite:
            self.player_sprite = PlayerSprite(player_x, player_y, radius=15)
        else:
            self.player_sprite.x = player_x
            self.player_sprite.y = player_y

        # Сохраняем параметры игрока в словарь для совместимости
        self.player = {
            'x': player_x,
            'y': player_y,
            'radius': 15,
            'color': arcade.color.DODGER_BLUE,
            'speed': 250 + (level * 10)
        }

        self.walls = self.wall_generator.get_level(level)
        self.thorns = self.wall_generator.get_thorns(level)
        self.antagonist = None
        self.antagonist2 = None

        if self.antagonist_active:
            if level == 0 or level % 2 == 0:
                ant_x = SCREEN_WIDTH - 100
                ant_y = SCREEN_HEIGHT - 100
            elif level == 4:
                ant_x = SCREEN_WIDTH - 100
                ant_y = SCREEN_HEIGHT - 220
            elif level == 7:
                ant_x = 100
                ant_y = 20
            else:
                ant_x = 100
                ant_y = 100
            self.antagonist_speed = 150 + (level * 18)
            self.antagonist = Antagonist(ant_x, ant_y, self.antagonist_speed)
            if level == 4:
                ant2_x = SCREEN_WIDTH // 2
                ant2_y = SCREEN_HEIGHT // 2
                self.antagonist2 = Antagonist(ant2_x, ant2_y,
                                              self.antagonist_speed,
                                              arcade.color.DARK_VIOLET,
                                              radius=18)

        self.targets = []
        attempts = 0
        while len(self.targets) < self.target_count and attempts < 1000:
            x = random.randint(50, SCREEN_WIDTH - 50)
            y = random.randint(50, SCREEN_HEIGHT - 50)
            valid_position = True
            for wall in self.walls:
                collision = wall.check_collision(x, y, 10)
                if collision and collision[2] < 10 + wall.thickness / 2:
                    valid_position = False
                    break
            for thorn in self.thorns:
                if thorn.check_collision(x, y, 10):
                    valid_position = False
                    break
            if self.antagonist:
                dist_to_antagonist = math.sqrt((x - self.antagonist.x) ** 2 +
                                               (y - self.antagonist.y) ** 2)
                if dist_to_antagonist < 100:
                    valid_position = False

            if self.antagonist2:
                dist_to_antagonist2 = math.sqrt((x - self.antagonist2.x) ** 2 +
                                                (y - self.antagonist2.y) ** 2)
                if dist_to_antagonist2 < 100:
                    valid_position = False

            if valid_position:
                dist_to_player = math.sqrt((x - self.player['x']) ** 2 +
                                           (y - self.player['y']) ** 2)
                if dist_to_player > 100:
                    self.targets.append({
                        'x': x,
                        'y': y,
                        'radius': 7,
                        'color': arcade.color.RED
                    })

            attempts += 1

    def check_wall_collision(self, new_x, new_y, radius=None):
        if radius is None:
            radius = self.player['radius']

        for wall in self.walls:
            collision = wall.check_collision(new_x, new_y, radius)
            if collision and collision[2] < radius + wall.thickness / 2:
                return True
        return False

    def check_thorns_collision(self):
        """Проверяем столкновение с шипами"""
        for thorn in self.thorns:
            if thorn.check_collision(self.player['x'], self.player['y'],
                                     self.player['radius']):
                print(f"Игрок коснулся шипов! Перезапуск уровня {self.current_level + 1}")
                self.setup(self.current_level)
                return True
        return False

    def check_antagonist_collision(self):
        """Проверяем столкновение с антагонистами"""
        if self.antagonist and self.antagonist_active:
            if self.antagonist.check_collision_with_player(
                    self.player['x'], self.player['y'], self.player['radius']):
                print(f"Антагонист поймал игрока! Перезапуск уровня {self.current_level + 1}")
                self.setup(self.current_level)
                return True
        if self.antagonist2 and self.antagonist_active:
            if self.antagonist2.check_collision_with_player(
                    self.player['x'], self.player['y'], self.player['radius']):
                print(f"Второй антагонист поймал игрока! Перезапуск уровня {self.current_level + 1}")
                self.setup(self.current_level)
                return True
        return False

    def check_target_collision(self):
        """Проверяем столкновение с целями"""
        collected = []
        for i, target in enumerate(self.targets):
            distance = math.sqrt((self.player['x'] - target['x']) ** 2 +
                                 (self.player['y'] - target['y']) ** 2)
            if distance < self.player['radius'] + target['radius']:
                collected.append(i)
                self.score += 1
                self.level_score += 1
                self.total_targets_collected += 1

        for i in sorted(collected, reverse=True):
            self.targets.pop(i)

        if not self.targets:
            if self.current_level < self.total_levels - 1:
                self.current_level += 1
                self.setup(self.current_level)
            else:
                # Игра завершена
                self.game_time = time.time() - self.start_time

                # Загружаем текущие рекорды
                records = GameRecords.load_records()

                # Проверяем, является ли текущий результат рекордом
                percentage = (
                            self.total_targets_collected / self.total_targets_possible * 100) if self.total_targets_possible > 0 else 0
                is_new_record = False

                if len(records["records"]) < 10 or self.score > records["records"][-1]["score"]:
                    is_new_record = True

                if is_new_record:
                    # Показываем окно ввода имени для нового рекорда
                    name_input_view = NameInputView(
                        self.total_targets_collected,
                        self.total_targets_possible,
                        self.score,
                        self.current_level + 1,
                        self.game_time
                    )
                    self.window.show_view(name_input_view)
                else:
                    # Показываем обычное финальное окно
                    final_view = FinalView(
                        self.total_targets_collected,
                        self.total_targets_possible,
                        self.score
                    )
                    self.window.show_view(final_view)

    def on_key_press(self, key, modifiers):
        self.keys_pressed.add(key)
        if arcade.key.KEY_1 <= key <= arcade.key.KEY_9:
            level = key - arcade.key.KEY_1
            if level < self.total_levels:
                self.setup(level)
        elif key == arcade.key.N:
            if self.current_level < self.total_levels - 1:
                self.setup(self.current_level + 1)
        elif key == arcade.key.P:
            if self.current_level > 0:
                self.setup(self.current_level - 1)
        elif key == arcade.key.R:
            self.setup(self.current_level)
        elif key == arcade.key.ESCAPE:
            # Возвращаемся в главное меню
            from main import MainMenu
            menu_view = MainMenu()
            self.window.show_view(menu_view)

    def on_key_release(self, key, modifiers):
        if key in self.keys_pressed:
            self.keys_pressed.remove(key)

    def on_update(self, delta_time):
        old_x, old_y = self.player['x'], self.player['y']
        dx, dy = 0, 0
        if arcade.key.LEFT in self.keys_pressed or arcade.key.A in self.keys_pressed:
            dx -= self.player['speed'] * delta_time
        if arcade.key.RIGHT in self.keys_pressed or arcade.key.D in self.keys_pressed:
            dx += self.player['speed'] * delta_time
        if arcade.key.UP in self.keys_pressed or arcade.key.W in self.keys_pressed:
            dy += self.player['speed'] * delta_time
        if arcade.key.DOWN in self.keys_pressed or arcade.key.S in self.keys_pressed:
            dy -= self.player['speed'] * delta_time
        if dx != 0 and dy != 0:
            factor = 0.7071
            dx *= factor
            dy *= factor
        new_x = old_x + dx
        if not self.check_wall_collision(new_x, old_y):
            self.player['x'] = new_x
            self.player_sprite.x = new_x
        else:
            small_step = dx / 10
            for i in range(10):
                test_x = old_x + small_step
                if not self.check_wall_collision(test_x, old_y):
                    self.player['x'] = test_x
                    self.player_sprite.x = test_x
                    old_x = test_x

        new_y = old_y + dy
        if not self.check_wall_collision(self.player['x'], new_y):
            self.player['y'] = new_y
            self.player_sprite.y = new_y
        else:
            small_step = dy / 10
            for i in range(10):
                test_y = old_y + small_step
                if not self.check_wall_collision(self.player['x'], test_y):
                    self.player['y'] = test_y
                    self.player_sprite.y = test_y
                    old_y = test_y

        if self.antagonist and self.antagonist_active:
            self.antagonist.update(self.player['x'], self.player['y'], delta_time, self.walls)
        if self.antagonist2 and self.antagonist_active:
            self.antagonist2.update(self.player['x'], self.player['y'], delta_time, self.walls)

        self.check_thorns_collision()
        self.check_antagonist_collision()
        self.check_target_collision()

    def on_draw(self):
        self.clear()
        self.world_camera.use()
        arcade.draw_texture_rect(self.texture, arcade.rect.XYWH(self.w // 2, self.h // 2, self.w, self.h))

        # Рисуем все элементы игры
        for wall in self.walls:
            wall.draw()
        for thorn in self.thorns:
            thorn.draw()
        for target in self.targets:
            arcade.draw_circle_filled(target['x'], target['y'],
                                      target['radius'], target['color'])

        # Рисуем игрока через спрайт
        self.player_sprite.draw()

        if self.antagonist and self.antagonist_active:
            self.antagonist.draw()
        if self.antagonist2 and self.antagonist_active:
            self.antagonist2.draw()

        self.gui_camera.use()

        # Время игры
        current_time = time.time() - self.start_time
        arcade.draw_text(f"Время: {current_time:.1f} сек",
                         SCREEN_WIDTH - 200, SCREEN_HEIGHT - 30, arcade.color.WHITE, 18)

        arcade.draw_text(f"Уровень: {self.current_level + 1}/{self.total_levels}",
                         10, SCREEN_HEIGHT - 30, arcade.color.WHITE, 20)
        arcade.draw_text(f"Очки: {self.score}",
                         10, SCREEN_HEIGHT - 60, arcade.color.WHITE, 18)
        arcade.draw_text(f"Всего собрано целей: {self.total_targets_collected}/{self.total_targets_possible}",
                         10, SCREEN_HEIGHT - 90, arcade.color.WHITE, 16)
        arcade.draw_text(f"Ваша скорость: {self.player['speed']:.0f}",
                         10, SCREEN_HEIGHT - 120, arcade.color.WHITE, 16)
        if self.antagonist and self.antagonist_active:
            arcade.draw_text(f"V антагониста: {self.antagonist.speed:.0f}",
                             10, SCREEN_HEIGHT - 150, arcade.color.RED, 16)

        if self.current_level == 4 and self.antagonist2 and self.antagonist_active:
            arcade.draw_text(f"V антагониста 2: {self.antagonist2.speed:.0f}",
                             10, SCREEN_HEIGHT - 180, arcade.color.DARK_VIOLET, 16)
        arcade.draw_text("Управление: WASD/Стрелки",
                         10, 70, arcade.color.LIGHT_GRAY, 16)
        arcade.draw_text("1-7: Выбор уровня | N: Следующий | P: Предыдущий | R: Перезапуск",
                         10, 45, arcade.color.LIGHT_GRAY, 14)
        arcade.draw_text("ESC: Возврат в меню",
                         10, 20, arcade.color.LIGHT_GRAY, 14)