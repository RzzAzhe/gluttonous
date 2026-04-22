# -*- coding: utf-8 -*-
import cocos
from cocos.director import director
import define


class MenuButton(cocos.text.Label):
    def __init__(self, text, callback, y_pos):
        super(MenuButton, self).__init__(text,
                                          font_name='SimHei',
                                          font_size=32,
                                          color=define.WHITE,
                                          anchor_x='center',
                                          anchor_y='center')
        self.callback = callback
        self.normal_color = define.WHITE
        self.hover_color = define.GOLD
        
        window_size = director.get_window_size()
        center_x = window_size[0] / 2
        self.position = (center_x, y_pos)
        
        self.width = self.element.content_width + 60
        self.height = 50


class MainMenuLayer(cocos.layer.Layer):
    is_event_handler = True
    
    def __init__(self):
        super(MainMenuLayer, self).__init__()
        
        window_size = director.get_window_size()
        center_x = window_size[0] / 2
        center_y = window_size[1] / 2
        
        title_shadow = cocos.text.Label('贪吃蛇大作战',
                                        font_name='SimHei',
                                        font_size=72,
                                        color=define.BLACK,
                                        anchor_x='center',
                                        anchor_y='center')
        title_shadow.position = (center_x + 3, center_y + 197)
        self.add(title_shadow, z=1)
        
        title = cocos.text.Label('贪吃蛇大作战',
                                font_name='SimHei',
                                font_size=72,
                                color=define.GOLD,
                                anchor_x='center',
                                anchor_y='center')
        title.position = (center_x, center_y + 200)
        self.add(title, z=2)
        
        subtitle = cocos.text.Label('GLUTTONOUS SNAKE',
                                   font_name='Arial',
                                   font_size=24,
                                   color=define.LIGHT_GRAY,
                                   anchor_x='center',
                                   anchor_y='center')
        subtitle.position = (center_x, center_y + 150)
        self.add(subtitle, z=2)
        
        self.buttons = []
        
        start_btn = MenuButton('开始游戏', self.on_start_game, center_y + 80)
        self.add(start_btn, z=5)
        self.buttons.append(start_btn)
        
        intro_btn = MenuButton('游戏说明', self.on_intro, center_y + 10)
        self.add(intro_btn, z=5)
        self.buttons.append(intro_btn)
        
        settings_btn = MenuButton('游戏设置', self.on_settings, center_y - 60)
        self.add(settings_btn, z=5)
        self.buttons.append(settings_btn)
        
        leaderboard_btn = MenuButton('积分榜', self.on_leaderboard, center_y - 130)
        self.add(leaderboard_btn, z=5)
        self.buttons.append(leaderboard_btn)
        
        quit_btn = MenuButton('退出游戏', self.on_quit, center_y - 200)
        self.add(quit_btn, z=5)
        self.buttons.append(quit_btn)
        
        hint = cocos.text.Label('点击按钮或使用方向键导航',
                                font_name='SimHei',
                                font_size=16,
                                color=define.LIGHT_GRAY,
                                anchor_x='center',
                                anchor_y='center')
        hint.position = (center_x, 60)
        self.add(hint, z=2)
        
        self.selected_index = 0
        self.update_selection()
    
    def on_mouse_motion(self, x, y, dx, dy):
        for i, btn in enumerate(self.buttons):
            if self.is_inside_button(x, y, btn):
                self.selected_index = i
                btn.element.color = btn.hover_color
            else:
                btn.element.color = btn.normal_color
        self.update_selection()
    
    def on_mouse_press(self, x, y, buttons, modifiers):
        for btn in self.buttons:
            if self.is_inside_button(x, y, btn):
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
    
    def update_selection(self):
        for i, btn in enumerate(self.buttons):
            if i == self.selected_index:
                btn.element.color = btn.hover_color
            else:
                btn.element.color = btn.normal_color
    
    def is_inside_button(self, x, y, btn):
        btn_x = btn.x - btn.width / 2
        btn_y = btn.y - btn.height / 2
        return (btn_x <= x <= btn_x + btn.width and
                btn_y <= y <= btn_y + btn.height)
    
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
