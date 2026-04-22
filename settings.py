# -*- coding: utf-8 -*-
import cocos
from cocos.director import director
import define
import json
import os

SETTINGS_FILE = 'settings.json'

DEFAULT_SETTINGS = {
    'resolution': (1600, 800),
    'snake_speed': 180,
    'enemy_speed': 150,
    'difficulty': 'normal'
}

RESOLUTIONS = [
    (800, 600),
    (1024, 768),
    (1280, 720),
    (1366, 768),
    (1600, 800),
    (1920, 1080)
]

DIFFICULTIES = ['easy', 'normal', 'hard']


def load_settings():
    if os.path.exists(SETTINGS_FILE):
        try:
            with open(SETTINGS_FILE, 'r', encoding='utf-8') as f:
                settings = json.load(f)
                if 'resolution' in settings:
                    settings['resolution'] = tuple(settings['resolution'])
                return settings
        except:
            pass
    return DEFAULT_SETTINGS.copy()


def save_settings(settings):
    try:
        with open(SETTINGS_FILE, 'w', encoding='utf-8') as f:
            json.dump(settings, f, ensure_ascii=False, indent=2)
    except:
        pass


def apply_settings(settings):
    define.WIDTH = settings.get('resolution', (1600, 800))[0]
    define.HEIGHT = settings.get('resolution', (1600, 800))[1]
    
    difficulty = settings.get('difficulty', 'normal')
    if difficulty == 'easy':
        define.SNAKE_SPEED = 150
        define.ENEMY_SPEED = 120
    elif difficulty == 'normal':
        define.SNAKE_SPEED = 180
        define.ENEMY_SPEED = 150
    elif difficulty == 'hard':
        define.SNAKE_SPEED = 220
        define.ENEMY_SPEED = 180


class SettingsButton(cocos.text.Label):
    def __init__(self, text, callback, x_pos, y_pos):
        super(SettingsButton, self).__init__(text,
                                              font_name='SimHei',
                                              font_size=28,
                                              color=define.WHITE,
                                              anchor_x='center',
                                              anchor_y='center')
        self.callback = callback
        self.normal_color = define.WHITE
        self.hover_color = define.GOLD
        self.position = (x_pos, y_pos)
        
        self.width = self.element.content_width + 40
        self.height = 45


class SettingsLayer(cocos.layer.Layer):
    is_event_handler = True
    
    def __init__(self):
        super(SettingsLayer, self).__init__()
        
        window_size = director.get_window_size()
        center_x = window_size[0] / 2
        center_y = window_size[1] / 2
        
        self.settings = load_settings()
        
        title = cocos.text.Label('游戏设置',
                                   font_name='SimHei',
                                   font_size=56,
                                   color=define.GOLD,
                                   anchor_x='center',
                                   anchor_y='center')
        title.position = (center_x, center_y + 220)
        self.add(title, z=1)
        
        self.buttons = []
        
        resolution_label = cocos.text.Label('分辨率:',
                                            font_name='SimHei',
                                            font_size=24,
                                            color=define.WHITE,
                                            anchor_x='right',
                                            anchor_y='center')
        resolution_label.position = (center_x - 100, center_y + 120)
        self.add(resolution_label, z=1)
        
        self.resolution_idx = 0
        for i, res in enumerate(RESOLUTIONS):
            if res == self.settings.get('resolution', (1600, 800)):
                self.resolution_idx = i
                break
        
        self.resolution_label = cocos.text.Label(
            '{}x{}'.format(*RESOLUTIONS[self.resolution_idx]),
            font_name='Arial',
            font_size=24,
            color=define.CYAN,
            anchor_x='center',
            anchor_y='center')
        self.resolution_label.position = (center_x + 50, center_y + 120)
        self.add(self.resolution_label, z=1)
        
        res_left_btn = SettingsButton('<', self.on_res_left, center_x - 180, center_y + 120)
        self.add(res_left_btn, z=1)
        self.buttons.append(res_left_btn)
        
        res_right_btn = SettingsButton('>', self.on_res_right, center_x + 180, center_y + 120)
        self.add(res_right_btn, z=1)
        self.buttons.append(res_right_btn)
        
        difficulty_label = cocos.text.Label('难度:',
                                           font_name='SimHei',
                                           font_size=24,
                                           color=define.WHITE,
                                           anchor_x='right',
                                           anchor_y='center')
        difficulty_label.position = (center_x - 100, center_y + 60)
        self.add(difficulty_label, z=1)
        
        self.difficulty_idx = 0
        for i, diff in enumerate(DIFFICULTIES):
            if diff == self.settings.get('difficulty', 'normal'):
                self.difficulty_idx = i
                break
        
        difficulty_names = ['简单', '普通', '困难']
        self.difficulty_label = cocos.text.Label(
            difficulty_names[self.difficulty_idx],
            font_name='SimHei',
            font_size=24,
            color=define.CYAN,
            anchor_x='center',
            anchor_y='center')
        self.difficulty_label.position = (center_x + 50, center_y + 60)
        self.add(self.difficulty_label, z=1)
        
        diff_left_btn = SettingsButton('<', self.on_diff_left, center_x - 180, center_y + 60)
        self.add(diff_left_btn, z=1)
        self.buttons.append(diff_left_btn)
        
        diff_right_btn = SettingsButton('>', self.on_diff_right, center_x + 180, center_y + 60)
        self.add(diff_right_btn, z=1)
        self.buttons.append(diff_right_btn)
        
        save_btn = SettingsButton('保存设置', self.on_save, center_x, center_y - 40)
        self.add(save_btn, z=1)
        self.buttons.append(save_btn)
        
        back_btn = SettingsButton('返回主菜单', self.on_back, center_x, center_y - 100)
        self.add(back_btn, z=1)
        self.buttons.append(back_btn)
        
        self.status_label = cocos.text.Label('',
                                             font_name='SimHei',
                                             font_size=20,
                                             color=define.LIME,
                                             anchor_x='center',
                                             anchor_y='center')
        self.status_label.position = (center_x, center_y - 170)
        self.add(self.status_label, z=1)
        
        hint = cocos.text.Label('按 ESC 返回主菜单',
                               font_name='SimHei',
                               font_size=16,
                               color=define.LIGHT_GRAY,
                               anchor_x='center',
                               anchor_y='center')
        hint.position = (center_x, 60)
        self.add(hint, z=1)
    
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
    
    def on_key_press(self, key, modifiers):
        if key == 65307:
            self.on_back()
    
    def is_inside_button(self, x, y, btn):
        btn_x = btn.x - btn.width / 2
        btn_y = btn.y - btn.height / 2
        return (btn_x <= x <= btn_x + btn.width and
                btn_y <= y <= btn_y + btn.height)
    
    def on_res_left(self):
        self.resolution_idx = (self.resolution_idx - 1) % len(RESOLUTIONS)
        self.settings['resolution'] = RESOLUTIONS[self.resolution_idx]
        self.resolution_label.element.text = '{}x{}'.format(*RESOLUTIONS[self.resolution_idx])
        self.status_label.element.text = ''
    
    def on_res_right(self):
        self.resolution_idx = (self.resolution_idx + 1) % len(RESOLUTIONS)
        self.settings['resolution'] = RESOLUTIONS[self.resolution_idx]
        self.resolution_label.element.text = '{}x{}'.format(*RESOLUTIONS[self.resolution_idx])
        self.status_label.element.text = ''
    
    def on_diff_left(self):
        self.difficulty_idx = (self.difficulty_idx - 1) % len(DIFFICULTIES)
        self.settings['difficulty'] = DIFFICULTIES[self.difficulty_idx]
        difficulty_names = ['简单', '普通', '困难']
        self.difficulty_label.element.text = difficulty_names[self.difficulty_idx]
        self.status_label.element.text = ''
    
    def on_diff_right(self):
        self.difficulty_idx = (self.difficulty_idx + 1) % len(DIFFICULTIES)
        self.settings['difficulty'] = DIFFICULTIES[self.difficulty_idx]
        difficulty_names = ['简单', '普通', '困难']
        self.difficulty_label.element.text = difficulty_names[self.difficulty_idx]
        self.status_label.element.text = ''
    
    def on_save(self):
        save_settings(self.settings)
        apply_settings(self.settings)
        self.status_label.element.text = '设置已保存！重启游戏以应用分辨率。'
    
    def on_back(self):
        from menu import MainMenuScene
        director.replace(MainMenuScene())


def SettingsScene():
    scene = cocos.scene.Scene(SettingsLayer())
    return scene
