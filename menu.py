# -*- coding: utf-8 -*-
import cocos
from cocos.director import director
import cocos.layer
import define
import math


class GradientBackground(cocos.layer.ColorLayer):
    def __init__(self):
        super(GradientBackground, self).__init__(0, 40, 20, 255)
        
        window_size = director.get_window_size()
        self.width = window_size[0]
        self.height = window_size[1]
        
        grid_color = (0, 80, 40, 80)
        self.create_grid(grid_color)
        
    def create_grid(self, color):
        grid_size = 40
        window_size = director.get_window_size()
        
        for x in range(0, int(window_size[0]), grid_size):
            line = cocos.layer.ColorLayer(color[0], color[1], color[2], color[3], 2, window_size[1])
            line.position = (x, 0)
            self.add(line, z=1)
        
        for y in range(0, int(window_size[1]), grid_size):
            line = cocos.layer.ColorLayer(color[0], color[1], color[2], color[3], window_size[0], 2)
            line.position = (0, y)
            self.add(line, z=1)


class MenuButton(cocos.layer.Layer):
    def __init__(self, text, callback, y_pos):
        super(MenuButton, self).__init__()
        
        self.callback = callback
        self.normal_bg_color = (20, 100, 50, 200)
        self.hover_bg_color = (30, 150, 80, 230)
        self.normal_text_color = define.WHITE
        self.hover_text_color = define.GOLD
        
        window_size = director.get_window_size()
        center_x = window_size[0] / 2
        self.position = (center_x, y_pos)
        
        self.width = 300
        self.height = 60
        
        self.bg = cocos.layer.ColorLayer(
            self.normal_bg_color[0], self.normal_bg_color[1], 
            self.normal_bg_color[2], self.normal_bg_color[3],
            self.width, self.height
        )
        self.bg.position = (-self.width / 2, -self.height / 2)
        self.add(self.bg, z=0)
        
        self.label = cocos.text.Label(text,
                                      font_name='SimHei',
                                      font_size=28,
                                      color=self.normal_text_color,
                                      anchor_x='center',
                                      anchor_y='center')
        self.label.position = (0, 0)
        self.add(self.label, z=1)
        
        self.is_hovered = False
        
    def set_hover(self, hovered):
        self.is_hovered = hovered
        if hovered:
            self.bg.r, self.bg.g, self.bg.b, self.bg.a = self.hover_bg_color
            self.label.element.color = self.hover_text_color
        else:
            self.bg.r, self.bg.g, self.bg.b, self.bg.a = self.normal_bg_color
            self.label.element.color = self.normal_text_color
    
    def is_inside(self, x, y):
        local_x = x - self.x
        local_y = y - self.y
        return (-self.width / 2 <= local_x <= self.width / 2 and
                -self.height / 2 <= local_y <= self.height / 2)


class DecorativeSnake(cocos.layer.Layer):
    def __init__(self):
        super(DecorativeSnake, self).__init__()
        
        window_size = director.get_window_size()
        self.segments = []
        self.direction = 0
        
        start_x = 100
        start_y = window_size[1] - 100
        
        for i in range(5):
            segment = cocos.layer.ColorLayer(0, 200, 100, 255, 30, 30)
            segment.position = (start_x - i * 35, start_y)
            self.add(segment, z=10)
            self.segments.append(segment)
        
        self.schedule(self.animate)
        
    def animate(self, dt):
        window_size = director.get_window_size()
        
        head = self.segments[0]
        speed = 2
        
        if self.direction == 0:
            head.x += speed
            if head.x > window_size[0] - 50:
                self.direction = 1
        elif self.direction == 1:
            head.y -= speed
            if head.y < 150:
                self.direction = 2
        elif self.direction == 2:
            head.x -= speed
            if head.x < 50:
                self.direction = 3
        elif self.direction == 3:
            head.y += speed
            if head.y > window_size[1] - 100:
                self.direction = 0
        
        for i in range(len(self.segments) - 1, 0, -1):
            self.segments[i].x = self.segments[i-1].x
            self.segments[i].y = self.segments[i-1].y


class MainMenuLayer(cocos.layer.Layer):
    is_event_handler = True
    
    def __init__(self):
        super(MainMenuLayer, self).__init__()
        
        window_size = director.get_window_size()
        center_x = window_size[0] / 2
        center_y = window_size[1] / 2
        
        self.background = GradientBackground()
        self.add(self.background, z=-10)
        
        self.decorative_snake = DecorativeSnake()
        self.add(self.decorative_snake, z=5)
        
        title_bg = cocos.layer.ColorLayer(0, 60, 30, 180, 500, 120)
        title_bg.position = (center_x - 250, center_y + 140)
        self.add(title_bg, z=1)
        
        title_shadow = cocos.text.Label('贪吃蛇大作战',
                                        font_name='SimHei',
                                        font_size=72,
                                        color=define.BLACK,
                                        anchor_x='center',
                                        anchor_y='center')
        title_shadow.position = (center_x + 4, center_y + 196)
        self.add(title_shadow, z=2)
        
        title = cocos.text.Label('贪吃蛇大作战',
                                font_name='SimHei',
                                font_size=72,
                                color=define.LIME,
                                anchor_x='center',
                                anchor_y='center')
        title.position = (center_x, center_y + 200)
        self.add(title, z=3)
        
        subtitle = cocos.text.Label('GLUTTONOUS SNAKE',
                                   font_name='Arial',
                                   font_size=24,
                                   color=define.LIGHT_GRAY,
                                   anchor_x='center',
                                   anchor_y='center')
        subtitle.position = (center_x, center_y + 150)
        self.add(subtitle, z=3)
        
        self.buttons = []
        
        start_btn = MenuButton('开始游戏', self.on_start_game, center_y + 60)
        self.add(start_btn, z=5)
        self.buttons.append(start_btn)
        
        intro_btn = MenuButton('游戏说明', self.on_intro, center_y - 20)
        self.add(intro_btn, z=5)
        self.buttons.append(intro_btn)
        
        settings_btn = MenuButton('游戏设置', self.on_settings, center_y - 100)
        self.add(settings_btn, z=5)
        self.buttons.append(settings_btn)
        
        leaderboard_btn = MenuButton('积分榜', self.on_leaderboard, center_y - 180)
        self.add(leaderboard_btn, z=5)
        self.buttons.append(leaderboard_btn)
        
        quit_btn = MenuButton('退出游戏', self.on_quit, center_y - 260)
        self.add(quit_btn, z=5)
        self.buttons.append(quit_btn)
        
        hint = cocos.text.Label('点击按钮或使用方向键导航 | ESC 退出游戏',
                                font_name='SimHei',
                                font_size=16,
                                color=define.LIGHT_GRAY,
                                anchor_x='center',
                                anchor_y='center')
        hint.position = (center_x, 40)
        self.add(hint, z=2)
        
        self.selected_index = 0
        self.update_selection()
    
    def on_mouse_motion(self, x, y, dx, dy):
        for i, btn in enumerate(self.buttons):
            if btn.is_inside(x, y):
                self.selected_index = i
                break
        self.update_selection()
    
    def on_mouse_press(self, x, y, buttons, modifiers):
        for btn in self.buttons:
            if btn.is_inside(x, y):
                btn.callback()
    
    def on_key_press(self, key, modifiers):
        if key == 65362:
            self.selected_index = (self.selected_index - 1) % len(self.buttons)
            self.update_selection()
        elif key == 65364:
            self.selected_index = (self.selected_index + 1) % len(self.buttons)
            self.update_selection()
        elif key == 65293 or key == 65421:
            self.buttons[self.selected_index].callback()
        elif key == 65307:
            self.on_quit()
    
    def update_selection(self):
        for i, btn in enumerate(self.buttons):
            btn.set_hover(i == self.selected_index)
    
    def on_start_game(self):
        from gluttonous import GameScene
        director.replace(GameScene())
    
    def on_intro(self):
        from intro import IntroScene
        director.replace(IntroScene())
    
    def on_settings(self):
        from settings import SettingsScene
        director.replace(SettingsScene())
    
    def on_leaderboard(self):
        from leaderboard import LeaderboardScene
        director.replace(LeaderboardScene())
    
    def on_quit(self):
        director.window.close()


def MainMenuScene():
    scene = cocos.scene.Scene(MainMenuLayer())
    return scene
