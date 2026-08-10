import math
import random
import string
import unicodedata
from elements import Element, GEM_ELEMENTS
from monsters import Monster
from party import Party
from utils import *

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
    攻撃対象選択
    '''
    def choose_attack_target(self, attacker: Monster, target_party: Party) -> Monster:
        # 死亡していないモンスターに絞る
        candidates = {e: monster for e, monster in target_party.members.items() if not monster.is_dead()}

        # 候補が1匹だけの場合
        if len(candidates) == 1:
            return list(candidates.values)[0]

        return 

    '''
    コンボ補正値取得
    '''
    def combo_scaling(self, banished_cnt: int):
        return 1.5 ** (banished_cnt - 3 + self._combo)

    '''
    ダメージ計算
    '''
    def calc_damage(self, atacker: Monster, target: Monster, banished_cnt: int):
        damage = atacker.ap - target.dp
        if damage <= 0:
            return 1
        
        # 属性補正
        damage *= atacker.element.get_effectiveness(target.element)

        # コンボ補正
        damage *= self.combo_scaling(banished_cnt)

        return int(math.ceil(damage))

    '''
    回復量計算
    '''
    def calc_recovery(self, banished_cnt) -> int:
        point = 20

        # コンボ補正
        point *= self.combo_scaling(banished_cnt)

        return int(math.ceil(point))

    '''
    ジェム補充
    '''
    def spawn_gems(self) -> bool:
        if (lack := self._field_range - len(self._gem_slot)) == 0:
            return False

        while 0 < lack:
            self._gem_slot.append(random.choice(GEM_ELEMENTS))
            lack -= 1
        return True

    '''
    ジェム左詰め
    '''
    def shift_gems(self):
        # ジェム左詰め
        self._gem_slot = [e for e in self._gem_slot if e != Element.VOID]
        self.print_gems(False)

        # 詰めコンボが発生した場合
        if self.do_banishment():
            self.shift_gems()

    '''
    ジェム消滅
    '''
    def do_banishment(self) -> bool:
        # 消滅ジェムが無い場合
        if (offset := self.get_banishable_offset()) == -1:
            return False

        # コンボ数インクリメント
        self._combo += 1

        # 消滅ジェムを無属性に変換
        seek = 0
        element = self._gem_slot[offset]
        while offset + seek < len(self._gem_slot):
            if self._gem_slot[offset + seek] != element:
                break
            self._gem_slot[offset + seek] = Element.VOID
            seek += 1
        self.print_gems(False)

        # コンボ表示
        if self._combo > 1:
            print(f'\n{self._combo} COMBO!!')

        # 回復/攻撃実行
        print()
        if element == Element.LIFE:
            self._players_party.recover(self.calc_recovery(seek))
        else:
            attacker = self._players_party.get_member(element)
            damage = self.calc_damage(attacker, self._enemy, seek)
            attacker.attack(self._enemy, damage)

        return True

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
    def get_banishable_offset(self) -> int:
        seek = 0
        while seek < len(self._gem_slot):
            chained_gem_length = self.chained_gem_length(seek)
            if chained_gem_length >= 3:
                return seek
            seek += chained_gem_length
        return -1

    '''
    ジェム消滅シーケンス
    '''
    def banish_gems(self):
        # ジェム補充
        if self.spawn_gems():
            self.print_gems()

        # 消滅が発生した場合
        if self.do_banishment():
            self.shift_gems()
            self.banish_gems()

    '''
    ジェム移動
    '''
    def move_gem(self, current: int, end: int):
        if current == end:
            self.print_gems()
            return

        if end - current > 0: # 左->右 への移動の場合
            next = current + 1
        else:                 # 左<-右 への移動の場合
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
        # ジェム表示
        self.print_gems()
        print()

        # コマンド入力受付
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
    def print_gems(self, index: bool = True):
        print()

        # ラベル表示
        if index:
            index_output = ''
            alphabets = list(string.ascii_uppercase)[:self._field_range]
            for alphabet in alphabets:
                index_output += f' {alphabet}  '
            print(index_output)

        # ジェム表示
        gem_output = ''
        for gem in self._gem_slot:
            gem_output += f'\033[4{gem.bgcolor_code}m {gem.symbol} \033[0m '
        print(gem_output)

    '''
    バトルフィールド情報テキスト取得
    '''
    def get_field_info(self) -> str:
        msg = self._players_party.get_party_status() + '\n'
        msg += get_h() + '\n'
        msg += self._enemy.get_status()
        return msg

    '''
    プレイヤーのターン開始メッセージ表示
    '''
    def show_player_turn_msg(self):
        msg = '【プレイヤーのターン】\n'
        msg += get_h() + '\n'
        msg += self.get_field_info()
        msg_window(msg)

    '''
    敵のターン開始メッセージ表示
    '''
    def show_enemy_turn_msg(self):
        msg_window('【敵のターン】')

    '''
    プレイヤーのターン
    '''
    def on_player_turn(self):
        # コンボ数リセット
        self._combo = 0

        # ターン開始メッセージ表示
        self.show_player_turn_msg()

        # ジェム移動コマンド受付
        command = self.get_command()

        # ジェム移動
        self.move_gem(self._field_index.index(command[0]), self._field_index.index(command[1]))

        # 消滅処理
        self.banish_gems()

        return self._enemy.is_dead()

    '''
    敵のターン
    '''
    def on_enemy_turn(self):
        self.show_enemy_turn_msg()
        self._enemy.enemy_attack(self._players_party)
        return self._players_party.is_dead()

    '''
    バトル
    '''
    def do_battle(self):
        msg_window(f'{self._enemy.get_display_name()}が現れた！')
        while True:
            if self.on_player_turn():
                return True

            if self.on_enemy_turn():
                return False
