import os
os.environ['COCOS2D_NOSOUND'] = '1'

import cocos
import cocos.layer
import cocos.scene
import cocos.text
from cocos.director import director

import pyglet
pyglet.mock_level = 1

import define
from arena import Arena
from gameover import Gameover
from settings import load_settings, apply_settings
from leaderboard import add_score


class PauseMenu(cocos.layer.ColorLayer):
    is_event_handler = True
    
    def __init__(self, game_layer):
        super(PauseMenu, self).__init__(200, 235, 235, 200, 400, 350)
        self.position = (director.get_window_size()[0] / 2 - 200,
                         director.get_window_size()[1] / 2 - 175)
        self.visible = False
        self.game_layer = game_layer
        
        self.title = cocos.text.Label('游戏暂停',
                                      font_name='SimHei',
                                      font_size=36,
                                      color=define.MAROON,
                                      anchor_x='center',
                                      anchor_y='center')
        self.title.position = 200, 300
        self.add(self.title)
        
        self.continue_btn = cocos.text.Label('继续游戏',
                                             font_name='SimHei',
                                             font_size=28,
                                             color=define.BLACK,
                                             anchor_x='center',
                                             anchor_y='center')
        self.continue_btn.position = 200, 220
        self.add(self.continue_btn)
        
        self.replay_btn = cocos.text.Label('重新开始',
                                           font_name='SimHei',
                                           font_size=28,
                                           color=define.BLACK,
                                           anchor_x='center',
                                           anchor_y='center')
        self.replay_btn.position = 200, 150
        self.add(self.replay_btn)
        
        self.menu_btn = cocos.text.Label('返回主菜单',
                                         font_name='SimHei',
                                         font_size=28,
                                         color=define.BLACK,
                                         anchor_x='center',
                                         anchor_y='center')
        self.menu_btn.position = 200, 80
        self.add(self.menu_btn)

    def on_mouse_press(self, x, y, buttons, modifiers):
        if not self.visible:
            return
        
        local_x = x - self.position[0]
        local_y = y - self.position[1]
        
        if 100 < local_x < 300 and 190 < local_y < 250:
            self.do_continue()
        elif 100 < local_x < 300 and 120 < local_y < 180:
            self.do_restart()
        elif 100 < local_x < 300 and 50 < local_y < 110:
            self.do_return_menu()

    def do_continue(self):
        self.visible = False
        self.game_layer.toggle_pause()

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
        
        if 100 < local_x < 300 and 190 < local_y < 250:
            self.continue_btn.element.color = define.GOLD
        else:
            self.continue_btn.element.color = define.BLACK
        
        if 100 < local_x < 300 and 120 < local_y < 180:
            self.replay_btn.element.color = define.GOLD
        else:
            self.replay_btn.element.color = define.BLACK
        
        if 100 < local_x < 300 and 50 < local_y < 110:
            self.menu_btn.element.color = define.GOLD
        else:
            self.menu_btn.element.color = define.BLACK


class GameLayer(cocos.layer.Layer):
    is_event_handler = True

    def __init__(self):
        super(GameLayer, self).__init__()
        self.arena = Arena()
        self.add(self.arena)
        
        window_size = director.get_window_size()
        
        self.score_label = cocos.text.Label('分数: ',
                                            font_name='SimHei',
                                            font_size=24,
                                            color=define.GOLD)
        self.score_label.position = 20, window_size[1] - 40
        self.add(self.score_label, 99999)
        
        self.score = cocos.text.Label('30',
                                      font_name='Times New Roman',
                                      font_size=24,
                                      color=define.GOLD)
        self.score.position = 100, window_size[1] - 40
        self.add(self.score, 99999)
        
        self.hint = cocos.text.Label('方向键控制移动 | ESC暂停',
                                    font_name='SimHei',
                                    font_size=16,
                                    color=define.WHITE)
        self.hint.position = window_size[0] - 250, window_size[1] - 30
        self.add(self.hint, 99999)

        self.gameover = Gameover()
        self.add(self.gameover, 100000)
        
        self.pause_menu = PauseMenu(self)
        self.add(self.pause_menu, 100001)
        
        self.is_paused = False

    def update_score(self):
        self.score.element.text = str(self.arena.snake.score)

    def end_game(self):
        final_score = self.arena.snake.score
        add_score(final_score)
        self.gameover.visible = True
        self.gameover.score.element.text = str(final_score)

    def on_mouse_press(self, x, y, buttons, modifiers):
        pass

    def on_key_press(self, key, modifiers):
        if key == 65307:
            if not self.gameover.visible:
                self.toggle_pause()

    def toggle_pause(self):
        self.is_paused = not self.is_paused
        if self.is_paused:
            self.arena.unschedule(self.arena.update)
            self.pause_menu.visible = True
        else:
            self.arena.schedule(self.arena.update)
            self.pause_menu.visible = False


def GameScene():
    scene = cocos.scene.Scene(GameLayer())
    return scene


def on_key_press(key, modifiers):
    pass

if __name__ == '__main__':
    settings = load_settings()
    apply_settings(settings)
    
    director.init(width=define.WIDTH,
                  height=define.HEIGHT,
                  caption="贪吃蛇大作战",
                  audio=False,
                  resizable=False)
    
    director.window.push_handlers(on_key_press)
    
    from menu import MainMenuScene
    director.run(MainMenuScene())
