# -*- coding: utf-8 -*-
import cocos
from cocos.director import director
import define


class IntroBackground(cocos.layer.ColorLayer):
    def __init__(self):
        super(IntroBackground, self).__init__(0, 40, 20, 255)
        
        window_size = director.get_window_size()
        self.width = window_size[0]
        self.height = window_size[1]
        
        grid_color = (0, 80, 40, 60)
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


class IntroLayer(cocos.layer.Layer):
    is_event_handler = True
    
    def __init__(self):
        super(IntroLayer, self).__init__()
        
        window_size = director.get_window_size()
        center_x = window_size[0] / 2
        center_y = window_size[1] / 2
        
        self.background = IntroBackground()
        self.add(self.background, z=-10)
        
        panel_bg = cocos.layer.ColorLayer(20, 80, 40, 220, 700, 550)
        panel_bg.position = (center_x - 350, center_y - 275)
        self.add(panel_bg, z=1)
        
        title = cocos.text.Label('游戏说明',
                                font_name='SimHei',
                                font_size=48,
                                color=define.LIME,
                                anchor_x='center',
                                anchor_y='center')
        title.position = (center_x, center_y + 250)
        self.add(title, z=2)
        
        intro_texts = [
            '【游戏名称】贪吃蛇大作战',
            '',
            '【游戏目标】',
            '  控制你的蛇吃掉地图上的彩色光点，',
            '  获得分数并让身体变长。',
            '',
            '【操作方式】',
            '  方向键 ↑ ↓ ← → 控制蛇的移动方向',
            '  ESC 键暂停游戏',
            '',
            '【游戏规则】',
            '  1. 吃掉小光点 +1 分，吃掉大光点 +2 分',
            '  2. 每获得 6 分，蛇的身体增加一节',
            '  3. 地图上有 7 条敌方 AI 蛇',
            '  4. 撞到边界或其他蛇的身体，游戏结束',
            '',
            '【提示】',
            '  注意躲避敌方蛇，利用地形和速度优势获胜！'
        ]
        
        y_pos = center_y + 180
        for text in intro_texts:
            if '【' in text:
                label = cocos.text.Label(text,
                                        font_name='SimHei',
                                        font_size=22,
                                        color=define.GOLD,
                                        anchor_x='center',
                                        anchor_y='center')
            else:
                label = cocos.text.Label(text,
                                        font_name='SimHei',
                                        font_size=20,
                                        color=define.WHITE,
                                        anchor_x='center',
                                        anchor_y='center')
            label.position = (center_x, y_pos)
            self.add(label, z=2)
            y_pos -= 32
        
        back_button = cocos.text.Label('按任意键返回主菜单',
                                      font_name='SimHei',
                                      font_size=24,
                                      color=define.SKY_BLUE,
                                      anchor_x='center',
                                      anchor_y='center')
        back_button.position = (center_x, center_y - 280)
        self.add(back_button, z=2)
    
    def on_key_press(self, key, modifiers):
        from menu import MainMenuScene
        director.replace(MainMenuScene())
    
    def on_mouse_press(self, x, y, buttons, modifiers):
        from menu import MainMenuScene
        director.replace(MainMenuScene())


def IntroScene():
    scene = cocos.scene.Scene(IntroLayer())
    return scene
