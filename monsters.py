import math
from dataclasses import dataclass
import elements
from party import Party
from utils import *

@dataclass
class Monster:
    name: str
    hp: int
    max_hp: int
    element: elements.Element
    ap: int
    dp: int

    '''
    表示名取得
    '''
    def get_display_name(self):
        symbol = self.element.symbol
        color = self.element.color_code
        return f'\033[{color}m{symbol}{self.name}{symbol}\033[0m'

    '''
    ステータス文字列取得
    '''
    def get_status(self) -> str:
        name = self.get_display_name()
        return f'{name} HP={self.hp}/{self.max_hp} 攻撃={self.ap} 防御={self.dp}'

    '''
    攻撃
    '''
    def attack(self, target: Monster, damage):
        print(f'{self.get_display_name()} の攻撃！')
        target.damaged(damage)

    '''
    被ダメージ
    '''
    def damaged(self, point: int):
        print(f'{self.get_display_name()} に {point} ポイントのダメージ！')

        if self.is_dead():
            print('OVER KILL!!')
            return

        self.hp -= point
        if self.hp <= 0:
            self.hp = 0
            print(f'{self.get_display_name()} は倒れた！')

    '''
    回復
    '''
    def recover(self, point: int):
        if self.is_dead():
            print('効果が無い。')
            return

        print(f'{self.player_name} の体力が {point} ポイント回復！')
        self.hp += point
        if self.max_hp > 0:
            self.hp = self.max_hp

    '''
    蘇生
    '''
    def resurrect(self):
        if not self.is_dead():
            return

        self.hp += int(math.ceil(self.max_hp / 2))
        print(f'{self.player_name} は復活した！')

    '''
    死亡判定
    '''
    def is_dead(self):
        return self.hp == 0

    '''
    攻撃(敵モンスター用)
    '''
    def enemy_attack(self, target):
        print(f'{self.get_display_name()} の攻撃！')
        target.damaged(self.ap)

MONSTER_DICT = {
    'slime': {
        'name': 'スライム',
        'hp': 100,
        'max_hp': 100,
        'element': elements.Element.WATER,
        'ap': 10,
        'dp': 1,
    },
    'goblin': {
        'name': 'ゴブリン',
        'hp': 200,
        'max_hp': 200,
        'element': elements.Element.SOIL,
        'ap': 20,
        'dp': 5,
    },
    'giant_bat': {
        'name': 'オオコウモリ',
        'hp': 300,
        'max_hp': 300,
        'element': elements.Element.WIND,
        'ap': 10,
        'dp': 1,
    },
    'werewolf': {
        'name': 'ウェアウルフ',
        'hp': 400,
        'max_hp': 400,
        'element': elements.Element.WIND,
        'ap': 40,
        'dp': 15,
    },
    'dragon': {
        'name': 'ドラゴン',
        'hp': 600,
        'max_hp': 600,
        'element': elements.Element.FIRE,
        'ap': 50,
        'dp': 20,
    },
    'seiryu': {
        'name': '青龍',
        'hp': 150,
        'max_hp': 150,
        'element': elements.Element.WIND,
        'ap': 15,
        'dp': 10,
    },
    'suzaku': {
        'name': '朱雀',
        'hp': 150,
        'max_hp': 150,
        'element': elements.Element.FIRE,
        'ap': 25,
        'dp': 10,
    },
    'byakko': {
        'name': '白虎',
        'hp': 150,
        'max_hp': 150,
        'element': elements.Element.SOIL,
        'ap': 20,
        'dp': 5,
    },
    'genbu': {
        'name': '玄武',
        'hp': 150,
        'max_hp': 150,
        'element': elements.Element.WATER,
        'ap': 20,
        'dp': 10,
    },
}

ENEMY_MONSTERS = [
    'slime',
    'goblin',
    'giant_bat',
    'werewolf',
    'dragon',
]

FRIEND_MONSTERS = [
    'seiryu',
    'suzaku',
    'byakko',
    'genbu',
]
