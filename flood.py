import random
from map import SIZE, NORMAL, FLOODED, SUNK

# 島を水没させる関数
def flood_island(island):
    candidates = []
    # 沈んでいないマスを探す
    for i in range(SIZE):
        for j in range(SIZE):
            if island[i][j] != SUNK:
                candidates.append([i, j])

    # 水没できるマスがない場合
    if len(candidates) == 0:
        return None

    # ランダムにマスを選ぶ
    position = random.choice(candidates)
    row = position[0]
    col = position[1]

    # 通常のマスなら水没
    if island[row][col] == NORMAL:
        island[row][col] = FLOODED
        print(position, "のマスが水没しました")
    # 水没したマスなら沈没
    elif island[row][col] == FLOODED:
        island[row][col] = SUNK
        print(position, "のマスが沈没しました")


# マスを修復する関数（エンジニア用）
def repair_tile(player, row, col, island):
    # 範囲チェック
    if not (0 <= row < SIZE and 0 <= col < SIZE):
        print("マップの範囲外です")
        return False

    # プレイヤーの現在地または隣接するマスか確認
    p_row = player["position"][0]
    p_col = player["position"][1]
    distance = abs(p_row - row) + abs(p_col - col)

    if distance > 1:
        print("現在いるマスまたは隣接するマスしか修復できません")
        return False

    # マスの状態を確認して修復
    if island[row][col] == FLOODED:
        island[row][col] = NORMAL
        print(f"[{row + 1}, {col + 1}] のマスを修復しました！")
        return True
    elif island[row][col] == NORMAL:
        print("そのマスは水没していません")
        return False
    elif island[row][col] == SUNK:
        print("沈没したマスは修復できません")
        return False

