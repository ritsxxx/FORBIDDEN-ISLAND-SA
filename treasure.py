import random

# -------------------------
# 財宝の初期配置
# -------------------------
def create_treasures(exit_position=None, players=None):
    """
    4つの財宝の座標をランダムに配置してリストで返す。
    脱出口やプレイヤーの初期位置とは重複しないようにする。
    """
    excluded = []
    if exit_position is not None:
        excluded.append(list(exit_position))
    if players:
        for p in players:
            if isinstance(p, dict) and "position" in p:
                excluded.append(list(p["position"]))
            elif isinstance(p, (list, tuple)):
                excluded.append(list(p))

    # デフォルトの除外位置（エンジニア[0,0], パイロット[3,3], 脱出口[1,2]）
    for default_pos in [[0, 0], [3, 3], [1, 2]]:
        if default_pos not in excluded:
            excluded.append(default_pos)

    # 4x4 マップ上のマスから除外位置を除いて4か所選ぶ
    cells = [[r, c] for r in range(4) for c in range(4) if [r, c] not in excluded]
    chosen = random.sample(cells, 4)

    # 財宝の種類ごとに1か所ずつ登録
    treasures = {
        "earth": [chosen[0]],
        "wind": [chosen[1]],
        "fire": [chosen[2]],
        "ocean": [chosen[3]]
    }

    return treasures

# -------------------------
# 財宝を回収する関数
# -------------------------
def collect_treasure(player, treasures):

    position = player["position"]

    # 財宝があるか確認
    for treasure_name in treasures:
        if position in treasures[treasure_name]:

           treasures[treasure_name].remove(position)

           print(treasure_name + "の財宝を回収しました！")
           if len(treasures[treasure_name]) == 0:
               del treasures[treasure_name]
           return True
    
    print("このマスには財宝がありません")
    return False
    
