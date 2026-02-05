import arcade
import math

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 800


class Wall:
    """Простой класс для стены"""

    def __init__(self, x1, y1, x2, y2, thickness=10):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.thickness = thickness

    def check_collision(self, px, py, radius):
        """Проверка столкновения с кругом"""
        if self.x1 == self.x2:
            dist_x = abs(px - self.x1)
            min_y = min(self.y1, self.y2)
            max_y = max(self.y1, self.y2)
            if min_y - radius <= py <= max_y + radius:
                return self.x1, py, dist_x
        elif self.y1 == self.y2:
            dist_y = abs(py - self.y1)
            min_x = min(self.x1, self.x2)
            max_x = max(self.x1, self.x2)
            if min_x - radius <= px <= max_x + radius:
                return (px, self.y1, dist_y)
        return None

    def draw(self):
        """Рисование стены"""
        arcade.draw_line(self.x1, self.y1, self.x2, self.y2,
                         arcade.color.BLACK, self.thickness)


class Thorns:
    """Класс для шипов, которые сбрасывают уровень при касании"""

    def __init__(self, x, y, width=30, height=30):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def check_collision(self, px, py, radius):
        """Проверка столкновения с игроком"""
        closest_x = max(self.x - self.width / 2, min(px, self.x + self.width / 2))
        closest_y = max(self.y - self.height / 2, min(py, self.y + self.height / 2))

        distance_x = px - closest_x
        distance_y = py - closest_y

        distance = math.sqrt(distance_x ** 2 + distance_y ** 2)

        return distance < radius

    def draw(self):
        """Отрисовка шипов"""
        spike_height = 15
        num_spikes = 3
        for i in range(num_spikes):
            spike_x = self.x - self.width / 2 + (i + 0.5) * (self.width / num_spikes)
            points = [
                (spike_x, self.y + self.height / 2),
                (spike_x - self.width / (num_spikes * 2), self.y + self.height / 2 - spike_height),
                (spike_x + self.width / (num_spikes * 2), self.y + self.height / 2 - spike_height)
            ]
            arcade.draw_polygon_filled(points, arcade.color.BLACK)
        for i in range(num_spikes):
            spike_x = self.x - self.width / 2 + (i + 0.5) * (self.width / num_spikes)
            points = [
                (spike_x, self.y - self.height / 2),
                (spike_x - self.width / (num_spikes * 2), self.y - self.height / 2 + spike_height),
                (spike_x + self.width / (num_spikes * 2), self.y - self.height / 2 + spike_height)
            ]
            arcade.draw_polygon_filled(points, arcade.color.BLACK)


class Antagonist:
    """Класс антагониста"""

    def __init__(self, x, y, speed=150, color=arcade.color.DARK_RED, radius=20):
        self.x = x
        self.y = y
        self.radius = radius
        self.speed = speed
        self.color = color
        self.path = []

    def update(self, player_x, player_y, delta_time, walls):
        """Обновление позиции антагониста"""
        dx = player_x - self.x
        dy = player_y - self.y
        distance = math.sqrt(dx ** 2 + dy ** 2)
        if distance > 0:
            dx = dx / distance
            dy = dy / distance
            old_x, old_y = self.x, self.y
            self.x += dx * self.speed * delta_time
            self.y += dy * self.speed * delta_time
            for wall in walls:
                collision = wall.check_collision(self.x, self.y, self.radius)
                if collision and collision[2] < self.radius + wall.thickness / 2:
                    self.x, self.y = old_x, old_y
                    self.x += dx * self.speed * delta_time
                    collision_x = wall.check_collision(self.x, old_y, self.radius)
                    if collision_x and collision_x[2] < self.radius + wall.thickness / 2:
                        self.x = old_x

                    self.y = old_y
                    self.y += dy * self.speed * delta_time
                    collision_y = wall.check_collision(old_x, self.y, self.radius)
                    if collision_y and collision_y[2] < self.radius + wall.thickness / 2:
                        self.y = old_y
                    break

    def check_collision_with_player(self, player_x, player_y, player_radius):
        """Проверка столкновения с игроком"""
        distance = math.sqrt((self.x - player_x) ** 2 + (self.y - player_y) ** 2)
        return distance < (self.radius + player_radius)

    def draw(self):
        """Отрисовка антагониста"""
        arcade.draw_circle_filled(self.x, self.y, self.radius, self.color)

        eye_radius = self.radius * 0.3
        left_eye_x = self.x - self.radius * 0.4
        right_eye_x = self.x + self.radius * 0.4
        eyes_y = self.y + self.radius * 0.2

        arcade.draw_circle_filled(left_eye_x, eyes_y, eye_radius, arcade.color.WHITE)
        arcade.draw_circle_filled(right_eye_x, eyes_y, eye_radius, arcade.color.WHITE)

        pupil_radius = eye_radius * 0.5
        arcade.draw_circle_filled(left_eye_x - pupil_radius * 0.5, eyes_y - pupil_radius * 0.5, pupil_radius,
                                  arcade.color.BLACK)
        arcade.draw_circle_filled(right_eye_x - pupil_radius * 0.5, eyes_y - pupil_radius * 0.5, pupil_radius,
                                  arcade.color.BLACK)

        mouth_width = self.radius * 0.6
        mouth_height = self.radius * 0.3
        arcade.draw_arc_filled(self.x, self.y - self.radius * 0.3, mouth_width, mouth_height,
                               arcade.color.BLACK, 0, 180)


class PlayerSprite:
    """Класс для спрайта игрока"""

    def __init__(self, x, y, radius=15):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = arcade.color.DODGER_BLUE

    def draw(self):
        """Отрисовка игрока"""
        arcade.draw_circle_filled(self.x, self.y, self.radius, self.color)

        eye_radius = self.radius * 0.3
        left_eye_x = self.x - self.radius * 0.4
        right_eye_x = self.x + self.radius * 0.4
        eyes_y = self.y + self.radius * 0.2

        arcade.draw_circle_filled(left_eye_x, eyes_y, eye_radius, arcade.color.WHITE)
        arcade.draw_circle_filled(right_eye_x, eyes_y, eye_radius, arcade.color.WHITE)

        pupil_radius = eye_radius * 0.5
        arcade.draw_circle_filled(left_eye_x, eyes_y, pupil_radius, arcade.color.BLACK)
        arcade.draw_circle_filled(right_eye_x, eyes_y, pupil_radius, arcade.color.BLACK)

        highlight_radius = pupil_radius * 0.3
        arcade.draw_circle_filled(left_eye_x + highlight_radius, eyes_y + highlight_radius,
                                  highlight_radius, arcade.color.WHITE)
        arcade.draw_circle_filled(right_eye_x + highlight_radius, eyes_y + highlight_radius,
                                  highlight_radius, arcade.color.WHITE)

        mouth_width = self.radius * 0.6
        mouth_height = self.radius * 0.2
        arcade.draw_arc_filled(self.x, self.y - self.radius * 0.2,
                               mouth_width, mouth_height,
                               arcade.color.BLACK, 180, 360)

        cheek_radius = self.radius * 0.15
        arcade.draw_circle_filled(self.x - self.radius * 0.5, self.y - self.radius * 0.1,
                                  cheek_radius, arcade.color.LIGHT_PINK)
        arcade.draw_circle_filled(self.x + self.radius * 0.5, self.y - self.radius * 0.1,
                                  cheek_radius, arcade.color.LIGHT_PINK)
