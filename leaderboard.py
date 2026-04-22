# -*- coding: utf-8 -*-
import cocos
from cocos.director import director
import define
import json
import os
from datetime import datetime

LEADERBOARD_FILE = 'leaderboard.json'

DEFAULT_LEADERBOARD = []


def load_leaderboard():
    if os.path.exists(LEADERBOARD_FILE):
        try:
            with open(LEADERBOARD_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            pass
    return DEFAULT_LEADERBOARD.copy()


def save_leaderboard(leaderboard):
    try:
        with open(LEADERBOARD_FILE, 'w', encoding='utf-8') as f:
            json.dump(leaderboard, f, ensure_ascii=False, indent=2)
    except:
        pass


def add_score(score):
    leaderboard = load_leaderboard()
    entry = {
        'score': score,
        'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    leaderboard.append(entry)
    leaderboard.sort(key=lambda x: x['score'], reverse=True)
    leaderboard = leaderboard[:10]
    save_leaderboard(leaderboard)
    return leaderboard


class LeaderboardBackground(cocos.layer.ColorLayer):
    def __init__(self):
        super(LeaderboardBackground, self).__init__(0, 40, 20, 255)
        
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


class LeaderboardLayer(cocos.layer.Layer):
    is_event_handler = True
    
    def __init__(self):
        super(LeaderboardLayer, self).__init__()
        
        window_size = director.get_window_size()
        center_x = window_size[0] / 2
        center_y = window_size[1] / 2
        
        self.background = LeaderboardBackground()
        self.add(self.background, z=-10)
        
        panel_bg = cocos.layer.ColorLayer(20, 80, 40, 220, 700, 550)
        panel_bg.position = (center_x - 350, center_y - 275)
        self.add(panel_bg, z=1)
        
        title = cocos.text.Label('积分榜',
                                font_name='SimHei',
                                font_size=48,
                                color=define.LIME,
                                anchor_x='center',
                                anchor_y='center')
        title.position = (center_x, center_y + 280)
        self.add(title, z=2)
        
        leaderboard = load_leaderboard()
        
        if leaderboard:
            header_rank = cocos.text.Label('排名',
                                           font_name='SimHei',
                                           font_size=24,
                                           color=define.CYAN,
                                           anchor_x='center',
                                           anchor_y='center')
            header_rank.position = (center_x - 200, center_y + 220)
            self.add(header_rank, z=2)
            
            header_score = cocos.text.Label('分数',
                                           font_name='SimHei',
                                           font_size=24,
                                           color=define.CYAN,
                                           anchor_x='center',
                                           anchor_y='center')
            header_score.position = (center_x, center_y + 220)
            self.add(header_score, z=2)
            
            header_date = cocos.text.Label('日期',
                                          font_name='SimHei',
                                          font_size=24,
                                          color=define.CYAN,
                                          anchor_x='center',
                                          anchor_y='center')
            header_date.position = (center_x + 200, center_y + 220)
            self.add(header_date, z=2)
            
            y_pos = center_y + 180
            for i, entry in enumerate(leaderboard[:10]):
                rank_text = '{}.'.format(i + 1)
                rank_label = cocos.text.Label(rank_text,
                                             font_name='SimHei',
                                             font_size=22,
                                             color=define.WHITE,
                                             anchor_x='center',
                                             anchor_y='center')
                rank_label.position = (center_x - 200, y_pos)
                self.add(rank_label, z=2)
                
                score_text = str(entry['score'])
                score_label = cocos.text.Label(score_text,
                                              font_name='SimHei',
                                              font_size=22,
                                              color=define.YELLOW,
                                              anchor_x='center',
                                              anchor_y='center')
                score_label.position = (center_x, y_pos)
                self.add(score_label, z=2)
                
                date_text = entry.get('date', '')
                date_label = cocos.text.Label(date_text,
                                             font_name='SimHei',
                                             font_size=18,
                                             color=define.LIME,
                                             anchor_x='center',
                                             anchor_y='center')
                date_label.position = (center_x + 200, y_pos)
                self.add(date_label, z=2)
                
                y_pos -= 45
        else:
            no_record = cocos.text.Label('暂无记录',
                                        font_name='SimHei',
                                        font_size=32,
                                        color=define.WHITE,
                                        anchor_x='center',
                                        anchor_y='center')
            no_record.position = (center_x, center_y)
            self.add(no_record, z=2)
            
            hint = cocos.text.Label('开始游戏，创造你的最高纪录！',
                                   font_name='SimHei',
                                   font_size=20,
                                   color=define.SKY_BLUE,
                                   anchor_x='center',
                                   anchor_y='center')
            hint.position = (center_x, center_y - 50)
            self.add(hint, z=2)
        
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


def LeaderboardScene():
    scene = cocos.scene.Scene(LeaderboardLayer())
    return scene
