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
