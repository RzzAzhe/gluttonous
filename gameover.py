# -*- coding: utf-8 -*-
import cocos
from cocos.director import director
import define


class Gameover(cocos.layer.ColorLayer):
    is_event_handler = True
    
    def __init__(self):
        super(Gameover, self).__init__(200, 235, 235, 200, 400, 300)
        self.position = (director.get_window_size()[0] / 2 - 200,
                         director.get_window_size()[1] / 2 - 150)
        self.visible = False
        
        self.title = cocos.text.Label('游戏结束',
                                      font_name='SimHei',
                                      font_size=36,
                                      color=define.MAROON)
        self.title.position = 200, 260
        self.add(self.title)
        
        self.score = cocos.text.Label('',
                                      font_name='SimHei',
                                      font_size=36,
                                      color=define.MAROON)
        self.score.position = 250, 200
        self.add(self.score)

        text = cocos.text.Label('SCORE: ',
                                font_name='SimHei',
                                font_size=24,
                                color=define.MAROON)
        text.position = 50, 200
        self.add(text)
        
        self.replay_btn = cocos.text.Label('重新开始',
                                           font_name='SimHei',
                                           font_size=28,
                                           color=define.BLACK)
        self.replay_btn.position = 200, 130
        self.add(self.replay_btn)
        
        self.menu_btn = cocos.text.Label('返回主菜单',
                                         font_name='SimHei',
                                         font_size=28,
                                         color=define.BLACK)
        self.menu_btn.position = 200, 70
        self.add(self.menu_btn)
        
        self.click_replay = False
        self.click_menu = False

    def on_mouse_press(self, x, y, buttons, modifiers):
        if not self.visible:
            return
        
        local_x = x - self.position[0]
        local_y = y - self.position[1]
        
        if 100 < local_x < 300 and 100 < local_y < 160:
            self.click_replay = True
            self.do_restart()
        elif 100 < local_x < 300 and 40 < local_y < 100:
            self.click_menu = True
            self.do_return_menu()

    def do_restart(self):
        from gluttonous import GameScene
        self.visible = False
        director.replace(GameScene())

    def do_return_menu(self):
        from menu import MainMenuScene
        self.visible = False
        director.replace(MainMenuScene())

    def on_mouse_motion(self, x, y, dx, dy):
        if not self.visible:
            return
        
        local_x = x - self.position[0]
        local_y = y - self.position[1]
        
        if 100 < local_x < 300 and 100 < local_y < 160:
            self.replay_btn.element.color = define.GOLD
        else:
            self.replay_btn.element.color = define.BLACK
        
        if 100 < local_x < 300 and 40 < local_y < 100:
            self.menu_btn.element.color = define.GOLD
        else:
            self.menu_btn.element.color = define.BLACK
