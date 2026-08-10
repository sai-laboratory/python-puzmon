import monsters
import elements
from typing import Optional
from utils import *

class Party:
    player_name: str
    _members: dict[elements.Element, Optional[monsters.Monster]]

    def __init__(self, player_name):
        self.player_name = player_name
        self.hp = 0
        self.max_hp = 0
        self._members = {
            elements.Element.FIRE: None,
            elements.Element.WIND: None,
            elements.Element.SOIL: None,
            elements.Element.WATER: None,
        }

    @property
    def members(self):
        return self._members
        
    def set_member(self, monster: monsters.Monster) -> bool:
        self._members[monster.element] = monster
        self.hp += monster.hp
        self.max_hp += monster.max_hp
        return True

    def get_member(self, element: elements.Element):
        return self._members[element]

    def get_party_status(self) -> str:
        msg = f'{self.player_name} のパーティ HP={self.hp}/{self.max_hp}'
        for element, monster in self._members.items():
            msg += '\n' + monster.get_status()
        return msg

    def damaged(self, point: int):
        print(f'{self.player_name} のパーティに {point} ポイントのダメージ！')
        self.hp -= point
        if self.hp <= 0:
            self.hp = 0
            print(f'{self.player_name} のパーティは全滅した！')

    def recover(self, point: int):
        print(f'{self.player_name} のパーティは {point} ポイント回復！')
        self.hp += point
        if self.hp > self.max_hp:
            self.hp = self.max_hp

    def is_dead(self):
        return self.hp == 0