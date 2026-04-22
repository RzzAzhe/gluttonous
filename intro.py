# -*- coding: utf-8 -*-
import cocos
from cocos.director import director
import define


class IntroLayer(cocos.layer.Layer):
    is_event_handler = True
    
    def __init__(self):
        super(IntroLayer, self).__init__()
        
        window_size = director.get_window_size()
        center_x = window_size[0] / 2
        center_y = window_size[1] / 2
        
        title = cocos.text.Label('游戏说明',
                                font_name='SimHei',
                                font_size=48,
                                color=define.GOLD,
                                anchor_x='center',
                                anchor_y='center')
        title.position = (center_x, center_y + 250)
        self.add(title)
        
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
            label = cocos.text.Label(text,
                                    font_name='SimHei',
                                    font_size=20,
                                    color=define.WHITE,
                                    anchor_x='center',
                                    anchor_y='center')
            label.position = (center_x, y_pos)
            self.add(label)
            y_pos -= 32
        
        back_button = cocos.text.Label('按任意键返回主菜单',
                                      font_name='SimHei',
                                      font_size=24,
                                      color=define.SKY_BLUE,
                                      anchor_x='center',
                                      anchor_y='center')
        back_button.position = (center_x, center_y - 280)
        self.add(back_button)
    
    def on_key_press(self, key, modifiers):
        from menu import MainMenuScene
        director.replace(MainMenuScene())
    
    def on_mouse_press(self, x, y, buttons, modifiers):
        from menu import MainMenuScene
        director.replace(MainMenuScene())


def IntroScene():
    scene = cocos.scene.Scene(IntroLayer())
    return scene
