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
            self.toggle_pause()

    def toggle_pause(self):
        self.is_paused = not self.is_paused
        if self.is_paused:
            self.arena.unschedule(self.arena.update)
        else:
            self.arena.schedule(self.arena.update)


def GameScene():
    scene = cocos.scene.Scene(GameLayer())
    return scene


def on_key_press(key, modifiers):
    if key == pyglet.window.key.ESCAPE:
        return True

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
