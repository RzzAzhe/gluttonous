# -*- coding: utf-8 -*-
import cocos
from cocos.director import director
import define


class MenuButton(cocos.text.Label):
    def __init__(self, text, callback, y_pos):
        super(MenuButton, self).__init__(text,
                                          font_name='Arial',
                                          font_size=32,
                                          color=define.WHITE)
        self.callback = callback
        self.normal_color = define.WHITE
        self.hover_color = define.GOLD
        window_size = director.get_window_size()
        self.position = (window_size[0] / 2, y_pos)


class MainMenuLayer(cocos.layer.ColorLayer):
    is_event_handler = True
    
    def __init__(self):
        super(MainMenuLayer, self).__init__(0, 0, 0, 255)
        
        window_size = director.get_window_size()
        center_x = window_size[0] / 2
        center_y = window_size[1] / 2
        
        title = cocos.text.Label('Gluttonous Snake',
                                 font_name='Arial',
                                 font_size=64,
                                 color=define.GOLD)
        title.position = (center_x, center_y + 200)
        self.add(title, z=1)
        
        self.buttons = []
        
        start_btn = MenuButton('Start Game', self.on_start_game, center_y + 100)
        self.add(start_btn, z=1)
        self.buttons.append(start_btn)
        
        intro_btn = MenuButton('How to Play', self.on_intro, center_y + 40)
        self.add(intro_btn, z=1)
        self.buttons.append(intro_btn)
        
        settings_btn = MenuButton('Settings', self.on_settings, center_y - 20)
        self.add(settings_btn, z=1)
        self.buttons.append(settings_btn)
        
        leaderboard_btn = MenuButton('Leaderboard', self.on_leaderboard, center_y - 80)
        self.add(leaderboard_btn, z=1)
        self.buttons.append(leaderboard_btn)
        
        quit_btn = MenuButton('Quit', self.on_quit, center_y - 140)
        self.add(quit_btn, z=1)
        self.buttons.append(quit_btn)
    
    def on_mouse_motion(self, x, y, dx, dy):
        for btn in self.buttons:
            if self.is_inside_button(x, y, btn):
                btn.element.color = btn.hover_color
            else:
                btn.element.color = btn.normal_color
    
    def on_mouse_press(self, x, y, buttons, modifiers):
        for btn in self.buttons:
            if self.is_inside_button(x, y, btn):
                btn.callback()
    
    def is_inside_button(self, x, y, btn):
        btn_width = len(btn.element.text) * 16
        btn_height = 40
        btn_x = btn.x - btn_width / 2
        btn_y = btn.y - btn_height / 2
        return (btn_x <= x <= btn_x + btn_width and
                btn_y <= y <= btn_y + btn_height)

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
