from battle import BattleField
from monsters import Monster
from monsters import MONSTER_DICT
from monsters import ENEMY_MONSTERS
from monsters import FRIEND_MONSTERS
from party import Party
from utils import *

'''
ダンジョン攻略
'''
def go_dungeon(players_party):
    msg_window(f'{players_party.player_name}はダンジョンに到着した')

    beated_monster_cnt = 0
    for key in ENEMY_MONSTERS:
        enemy = Monster(**MONSTER_DICT[key])
        battle_field = BattleField(players_party, enemy)

        if battle_field.do_battle():
            beated_monster_cnt += 1
            msg_window(f'{players_party.player_name}達は更に奥へと進んだ')
        else:
            break

    return beated_monster_cnt

'''
パーティ編成
'''
def organize_party(player_name, friends) -> Party:
    players_party = Party(player_name)
    for key in friends:
        players_party.set_member(Monster(**MONSTER_DICT[key]))
    return players_party

'''
プレイヤー名入力
'''
def input_player_name() -> str:
    print()
    while True:
        if (player_name := input('プレイヤー名を入力して下さい >> ')) != '':
            return player_name

'''
メイン処理
'''
def main():
    # タイトル表示
    print_title()

    # プレイヤー名入力
    player_name = input_player_name()

    # パーティ編成
    players_party = organize_party(player_name, FRIEND_MONSTERS)

    # ダンジョンに行く
    beated_cnt = go_dungeon(players_party)

    # リザルト表示
    print_result(beated_cnt, len(ENEMY_MONSTERS))

main()
