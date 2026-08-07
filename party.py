import monsters
import elements
from typing import Optional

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

    def set_member(self, monster: monsters.Monster) -> bool:
        self._members[monster.element] = monster
        self.hp += monster.hp
        self.max_hp += monster.max_hp
        return True

    def get_member(self, element: elements.Element):
        return self._members[element]
    
    def show_party(self):
        print('==================================================')
        print(f'{self.player_name}のパーティ HP={self.hp}/{self.max_hp}')
        for element, monster in self._members.items():
            name = monster.get_display_name()
            print(f'{name} HP={monster.hp}/{monster.max_hp} 攻撃={monster.ap} 防御={monster.dp}')
        print('==================================================')

    def damaged(self, point: int):
        print(f'{self.player_name}のパーティに{point}ポイントのダメージ！')
        self.hp -= point
        if self.hp <= 0:
            self.hp = 0
            print(f'{self.player_name}のパーティは全滅した！')

    def recover(self, point: int):
        print(f'{self.player_name}のパーティは{point}ポイント回復！')
        self.hp += point
        if self.max_hp > 0:
            self.hp = self.max_hp

    def is_dead(self):
        return self.hp == 0