from battle import BattleField
from monsters import Monster
from monsters import MONSTER_DICT
from monsters import ENEMY_MONSTERS
from monsters import FRIEND_MONSTERS
from party import Party

'''
ダンジョン攻略
'''
def go_dungeon(players_party):
    print(f'{players_party.player_name}はダンジョンに到着した')

    beated_monster_cnt = 0
    for key in ENEMY_MONSTERS:
        enemy = Monster(**MONSTER_DICT[key])
        battle_field = BattleField(players_party, enemy)

        if battle_field.do_battle():
            beated_monster_cnt += 1
            print(f'{players_party.player_name}達は更に奥へと進んだ')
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
メイン処理
'''
def main():
    print('*** Puzzle & Monsters ***')

    # プレイヤー名入力
    player_name = input('プレイヤー名を入力して下さい >> ')

    # パーティ編成
    players_party = organize_party(player_name, FRIEND_MONSTERS)

    beated_monster_cnt = go_dungeon(players_party)

    if beated_monster_cnt == len(ENEMY_MONSTERS):
        print('*** GAME CLEARD!! ***')
    else:
        print('*** GAME OVER!! ***')

    print(f'討伐数：{beated_monster_cnt}')

main()
