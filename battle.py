import math
import random
import string
import unicodedata
from elements import Element, GEM_ELEMENTS
from monsters import Monster
from party import Party

class BattleField:
    _players_party: Party
    _enemy: Monster
    _gem_slot: list[Element]
    _field_range: int = 14
    _field_index: list[str]
    _combo: int

    '''
    初期化
    '''
    def __init__(self, players_party, enemy):
        self._players_party = players_party
        self._enemy = enemy
        self._gem_slot = []
        self._field_index = list(string.ascii_uppercase)[:self._field_range]
        self._combo = 0
        self.spawn_gems()

    '''
    ジェム補充
    '''
    def spawn_gems(self):
        lack = self._field_range - len(self._gem_slot)
        while 0 < lack:
            self._gem_slot.append(random.choice(GEM_ELEMENTS))
            lack -= 1

    '''
    ジェム左詰め
    '''
    def shift_gems(self):
        seek = 0
        while seek < len(self._gem_slot):
            if self._gem_slot[seek] == Element.VOID:
                self._gem_slot.pop(seek)
            else: seek += 1

    '''
    ジェム消滅
    '''
    def banish_gems(self, offset: int):
        # コンボ表示
        if self._combo > 1:
            print(f'{self._combo} COMBO!!')

        # 消滅ジェムを無属性に変換
        seek = 0
        element = self._gem_slot[offset]
        while offset + seek < len(self._gem_slot):
            if self._gem_slot[offset + seek] != element:
                break
            self._gem_slot[offset + seek] = Element.VOID
            seek += 1

        # 回復/攻撃実行
        if element == Element.LIFE:
            self._players_party.recover(calc_recovery())
        else:
            attacker = self._players_party.get_member(element)
            damage = calc_damage(attacker, self._enemy)
            attacker.attack(self._enemy, damage)

        # ジェム左詰め
        self.shift_gems()

        #ジェム補充
        self.spawn_gems()


    '''
    接続ジェム数取得
    '''
    def chained_gem_length(self, offset :int) -> int:
        seek = 1
        while offset + seek < len(self._gem_slot):
            if self._gem_slot[offset] != self._gem_slot[offset + seek]:
                break
            seek += 1
        return seek

    '''
    消滅可能箇所判定
    '''
    def check_banishable(self) -> int:
        seek = 0
        while seek < len(self._gem_slot):
            chained_gem_length = self.chained_gem_length(seek)
            if chained_gem_length >= 3:
                return seek
            seek += chained_gem_length
        return -1

    '''
    ジェム移動
    '''
    def move_gem(self, current: int, end: int):
        if current == end:
            return

        if end - current > 0: # 左->右 への移動の場合
            next = current + 1
        else:               # 左<-右 への移動の場合
            next = current - 1

        self._gem_slot[current], self._gem_slot[next] = self._gem_slot[next], self._gem_slot[current]
        return self.move_gem(next, end)

    '''
    バトルコマンド入力チェック
    '''
    def check_valid_command(self, command: list) -> bool:
        set_command = set(command)

        if len(set_command) != 2:
            return False

        if len(set_command & set(self._field_index)) != 2:
            return False

        return True

    '''
    バトルコマンド入力受付
    '''
    def get_command(self) -> list:
        command: list
        while True:
            command = list(unicodedata.normalize("NFKC", input('コマンド >> ')).upper())
            if self.check_valid_command(command):
                break
            print('コマンドが不正です。再入力して下さい。')
        return command

    '''
    バトルフィールドのジェム表示
    '''
    def print_gems(self):
        index_output = ''
        alphabets = list(string.ascii_uppercase)[:self._field_range]
        for alphabet in alphabets:
            index_output += f' {alphabet}  '
        print(index_output)

        gem_output = ''
        for gem in self._gem_slot:
            gem_output += f'\033[4{gem.bgcolor_code}m {gem.symbol} \033[0m '
        print(gem_output)

    '''
    プレイヤーのターン
    '''
    def on_player_turn(self):
        print('==================================================')
        print('【プレイヤーのターン】')
        self._players_party.show_party()
        self._enemy.show_status()

        # ジェム移動コマンド受付
        self.print_gems()
        command = self.get_command()

        # ジェム移動
        self.move_gem(self._field_index.index(command[0]), self._field_index.index(command[1]))
        self.print_gems()

        # 消滅処理
        self._combo = 0
        while True:
            banishable_point = self.check_banishable()
            if banishable_point == -1:
                break
            self._combo += 1
            self.banish_gems(banishable_point)

        self.print_gems()
        return self._enemy.is_dead()

    '''
    敵のターン
    '''
    def on_enemy_turn(self):
        print('==================================================')
        print('【敵のターン】')
        self._enemy.enemy_attack(self._players_party)
        return self._players_party.is_dead()

    '''
    バトル
    '''
    def do_battle(self):
        print(f'{self._enemy.get_display_name()}が現れた！')
        while True:
            if self.on_player_turn():
                return True

            if self.on_enemy_turn():
                return False

'''
ダメージ計算
'''
def calc_damage(atacker: Monster, target: Monster):
    return 100
    damage = atacker.ap - target.dp
    if damage <= 0:
        return 1
    damage *= atacker.element.get_effectiveness(target.element)

    return int(math.ceil(damage))

'''
回復量計算
'''
def calc_recovery() -> int:
    return 20
