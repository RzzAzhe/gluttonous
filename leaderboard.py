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


class LeaderboardLayer(cocos.layer.ColorLayer):
    is_event_handler = True
    
    def __init__(self):
        super(LeaderboardLayer, self).__init__(0, 0, 0, 255)
        
        window_size = director.get_window_size()
        center_x = window_size[0] / 2
        center_y = window_size[1] / 2
        
        title = cocos.text.Label('积分榜',
                                font_name='SimHei',
                                font_size=48,
                                color=define.GOLD)
        title.position = (center_x, center_y + 280)
        self.add(title)
        
        leaderboard = load_leaderboard()
        
        if leaderboard:
            header_score = cocos.text.Label('分数',
                                           font_name='SimHei',
                                           font_size=24,
                                           color=define.CYAN)
            header_score.position = (center_x - 150, center_y + 220)
            self.add(header_score)
            
            header_date = cocos.text.Label('日期',
                                          font_name='SimHei',
                                          font_size=24,
                                          color=define.CYAN)
            header_date.position = (center_x + 150, center_y + 220)
            self.add(header_date)
            
            y_pos = center_y + 180
            for i, entry in enumerate(leaderboard[:10]):
                rank_text = '{}.'.format(i + 1)
                rank_label = cocos.text.Label(rank_text,
                                             font_name='SimHei',
                                             font_size=22,
                                             color=define.WHITE)
                rank_label.position = (center_x - 250, y_pos)
                self.add(rank_label)
                
                score_text = str(entry['score'])
                score_label = cocos.text.Label(score_text,
                                              font_name='SimHei',
                                              font_size=22,
                                              color=define.YELLOW)
                score_label.position = (center_x - 150, y_pos)
                self.add(score_label)
                
                date_text = entry.get('date', '')
                date_label = cocos.text.Label(date_text,
                                             font_name='SimHei',
                                             font_size=18,
                                             color=define.LIME)
                date_label.position = (center_x + 150, y_pos)
                self.add(date_label)
                
                y_pos -= 45
        else:
            no_record = cocos.text.Label('暂无记录',
                                        font_name='SimHei',
                                        font_size=32,
                                        color=define.WHITE)
            no_record.position = (center_x, center_y)
            self.add(no_record)
            
            hint = cocos.text.Label('开始游戏，创造你的最高纪录！',
                                   font_name='SimHei',
                                   font_size=20,
                                   color=define.SKY_BLUE)
            hint.position = (center_x, center_y - 50)
            self.add(hint)
        
        back_button = cocos.text.Label('按任意键返回主菜单',
                                      font_name='SimHei',
                                      font_size=24,
                                      color=define.SKY_BLUE)
        back_button.position = (center_x, center_y - 280)
        self.add(back_button)
    
    def on_key_press(self, key, modifiers):
        from menu import MainMenuScene
        director.replace(MainMenuScene())
    
    def on_mouse_press(self, x, y, buttons, modifiers):
        from menu import MainMenuScene
        director.replace(MainMenuScene())


def LeaderboardScene():
    scene = cocos.scene.Scene(LeaderboardLayer())
    return scene
