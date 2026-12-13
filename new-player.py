
from data import SIZE, SUNK


# プレイヤーの初期設定を行う関数
def create_players():

    # 2人のプレイヤーの情報を辞書で管理する
    players = [
        {
            "name": "エンジニア",       # プレイヤーの名前
            "role": "engineer",        # プレイヤーの役割
            "position": [0, 0],        # 初期位置（行、列）
            "actions": 3,              # 残りアクション数
            "special_used": False,     # 特殊能力を使ったかどうか
            "hand": []                 # プレイヤーが持っているカード
        },
        {
            "name": "パイロット",
            "role": "pilot",
            "position": [3, 3],
            "actions": 3,
            "special_used": False,
            "hand": []
        }
    ]

    # 設定した2人のプレイヤー情報を返す
    return players


# エンジニアの移動を行う関数
def move_engineer(player, direction, island):

    # 残りアクション数がない場合は移動できない
    if player["actions"] <= 0:
        print("アクションが残っていません")
        return False

    # プレイヤーの現在位置から行番号と列番号を取り出す
    row = player["position"][0]
    col = player["position"][1]

    # 入力された方向に応じて移動先の位置を計算する
    if direction == "w":
        row = row - 1
    elif direction == "s":
        row = row + 1
    elif direction == "a":
        col = col - 1
    elif direction == "d":
        col = col + 1
    else:
        print("入力が正しくありません")
        return False

    # 移動先がマップの範囲内か確認する
    if 0 <= row < SIZE and 0 <= col < SIZE:

        # 移動先が沈没していないか確認する
        if island[row][col] != SUNK:

            # 移動先をプレイヤーの現在位置として登録する
            player["position"] = [row, col]

            # 移動に成功したのでアクション数を1減らす
            player["actions"] = player["actions"] - 1

            return True

        else:
            print("そのマスには移動できません")
            return False

    else:
        print("マップの範囲外です")
        return False


# パイロットの移動を行う関数
def move_pilot(player, row, col, island):

    # 残りアクション数がない場合は移動できない
    if player["actions"] <= 0:
        print("アクションが残っていません")
        return False

    # 移動先がマップの範囲内か確認する
    if not (0 <= row < SIZE and 0 <= col < SIZE):
        print("マップの範囲外です")
        return False

    # 移動先が沈没していないか確認する
    if island[row][col] == SUNK:
        print("そのマスには移動できません")
        return False

    # プレイヤーの現在位置を取り出す
    current_row = player["position"][0]
    current_col = player["position"][1]

    # 現在いるマスを移動先に指定していないか確認する
    if current_row == row and current_col == col:
        print("現在いるマスです")
        return False

    # 現在地と移動先の距離を計算する
    distance = abs(current_row - row) + abs(current_col - col)

    # 距離が1の場合は隣接マスへの通常移動
    if distance == 1:

        # 移動先をプレイヤーの現在位置として登録する
        player["position"] = [row, col]

        # 移動に成功したのでアクション数を1減らす
        player["actions"] = player["actions"] - 1

        return True

    else:

        # 特殊能力をすでに使っている場合は遠くへ移動できない
        if player["special_used"]:
            print("特殊能力はこのターン使用済みです")
            return False

        # 特殊能力を使って移動先へ移動する
        player["position"] = [row, col]

        # 移動に成功したのでアクション数を1減らす
        player["actions"] = player["actions"] - 1

        # このターンは特殊能力を使用済みにする
        player["special_used"] = True

        return True


# ターン開始時の処理を行う関数
def start_turn(player):

    # 新しいターンなのでアクション数を3に戻す
    player["actions"] = 3

    # 新しいターンなので特殊能力の使用状態をリセットする
    player["special_used"] = False
