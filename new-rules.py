
'''
# FORBIDDEN ISLAND
# ゲームの勝利条件と敗北条件を管理するプログラム
'''

from data import SUNK


# ゲームの勝敗を確認する関数
def check_game(island, players, treasures, exit_position):

    # 脱出口の行番号と列番号を取り出す
    exit_row = exit_position[0]
    exit_col = exit_position[1]

    # 脱出口が沈んだら敗北
    if island[exit_row][exit_col] == SUNK:
        return "lose"

    # プレイヤーが沈んだマスにいたら敗北
    for player in players:

        row = player["position"][0]
        col = player["position"][1]

        if island[row][col] == SUNK:
            return "lose"

    # 残っている財宝のマスが沈んだら敗北
    for treasure_name in treasures:

        for position in treasures[treasure_name]:

            row = position[0]
            col = position[1]

            if island[row][col] == SUNK:
                return "lose"

    # 財宝をすべて回収しているか確認
    if len(treasures) == 0:

        # 2人とも脱出口に到着しているか確認
        if (players[0]["position"] == exit_position and
                players[1]["position"] == exit_position):

            # どちらか1人がヘリコプターカードを持っているか確認
            for player in players:

                for card in player.get("hand", []):

                    if card.get("name") == "helicopter":
                        return "win"

    # まだ勝利・敗北していない場合
    return "continue"
