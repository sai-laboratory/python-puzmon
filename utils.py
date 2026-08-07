def print_title():
    print('*******************************************************')
    print('*                                                     *')
    print('*                ~ Puzzle & Monsters ~                *')
    print('*                                                     *')
    print('*******************************************************')

def get_h() -> str:
    return '======================================================='

def msg_window(msg: str):
    print()
    print(get_h() + '\n' + msg + '\n' + get_h())

def print_result(beated_cnt: int, max_cnt: int):
    if beated_cnt == max_cnt:
        print( '*******************************************************')
        print( '*                                                     *')
        print( '*               *** GAME CLEARED!! ***                *')
        print(f'*                    討伐数 {beated_cnt} / {max_cnt}                     *')
        print( '*                                                     *')
        print( '*******************************************************')
    else:
        print( '*******************************************************')
        print( '*                                                     *')
        print( '*                 *** GAME OVER!! ***                 *')
        print(f'*                    討伐数 {beated_cnt} / {max_cnt}                     *')
        print( '*                                                     *')
        print( '*******************************************************')
