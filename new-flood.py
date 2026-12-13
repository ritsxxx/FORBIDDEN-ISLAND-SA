
from data import SIZE, NORMAL, FLOODED, SUNK
from card import draw_flood_card, remove_flood_card


# 水没カードを使って島を水没させる関数
def flood_island(island, flood_deck, flood_discard, drawn_this_turn):

    # 水没カードを1枚引く
    position = draw_flood_card(
        flood_deck, flood_discard, drawn_this_turn
    )

    # 引けるカードがない場合は処理を終了する
    if position is None:
        return None

    # 引いたカードの行番号と列番号を取り出す
    row = position[0]
    col = position[1]

    # 通常状態の場合は水没状態にする
    if island[row][col] == NORMAL:

        island[row][col] = FLOODED
        print(position, "のマスが水没しました")

    # すでに水没状態の場合は沈没状態にする
    elif island[row][col] == FLOODED:

        island[row][col] = SUNK
        print(position, "のマスが沈没しました")

        # 沈没したマスの水没カードを取り除く
        remove_flood_card(flood_discard, position)

    return position


# マスを修復する関数
def repair_tile(player, row, col, island):

    # 修復するマスがマップの範囲内か確認する
    if not (0 <= row < SIZE and 0 <= col < SIZE):
        print("マップの範囲外です")
        return False

    # プレイヤーの現在位置を取り出す
    p_row = player["position"][0]
    p_col = player["position"][1]

    # プレイヤーの現在地から修復するマスまでの距離を計算する
    row_distance = abs(p_row - row)
    col_distance = abs(p_col - col)

    # エンジニアは周囲8マスまで修復できる
    if player["role"] == "engineer":

        if row_distance > 1 or col_distance > 1:
            print("現在地または周囲8マスまで修復できます")
            return False

    # パイロットは上下左右と現在地を修復できる
    elif player["role"] == "pilot":

        distance = row_distance + col_distance

        if distance > 1:
            print("現在地または上下左右のマスを修復できます")
            return False

    else:
        print("このプレイヤーは修復できません")
        return False

    # 水没状態の場合は通常状態に戻す
    if island[row][col] == FLOODED:

        island[row][col] = NORMAL
        print(f"[{row + 1}, {col + 1}] のマスを修復しました！")
        return True

    # 通常状態の場合
    elif island[row][col] == NORMAL:

        print("そのマスは水没していません")
        return False

    # 沈没状態の場合
    elif island[row][col] == SUNK:

        print("沈没したマスは修復できません")
        return False

    return False
