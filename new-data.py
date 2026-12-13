
# マスの状態
NORMAL = 0    # 通常
FLOODED = 1   # 水没
SUNK = 2      # 沈没

# マップの大きさ
SIZE = 4

# 財宝の種類
TREASURE_TYPES = ["earth", "wind", "fire", "ocean"]


# 島を作る関数
def create_island():

    # 通常状態のマスを4×4で作る
    island = []

    for row in range(SIZE):
        line = []

        for col in range(SIZE):
            line.append(NORMAL)

        island.append(line)

    return island


# create_mapという名前でも島を作れるようにする
create_map = create_island
