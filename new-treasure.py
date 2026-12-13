
import random
from data import SIZE, TREASURE_TYPES


# 財宝の初期配置を行う関数
def create_treasures(exit_position=None, players=None):

    # 4×4のマスをすべて候補として用意する
    cells = []

    for row in range(SIZE):
        for col in range(SIZE):
            cells.append([row, col])

    # 財宝を配置しない場所を記録する
    excluded = []

    # 脱出口の位置を候補から除外する
    if exit_position is not None:
        excluded.append(list(exit_position))

    # プレイヤーの初期位置を候補から除外する
    if players is not None:
        for player in players:
            excluded.append(list(player["position"]))

    # 除外する場所を候補から取り除く
    for position in excluded:
        if position in cells:
            cells.remove(position)

    # 財宝を配置する8か所をランダムに選ぶ
    chosen = random.sample(cells, len(TREASURE_TYPES) * 2)

    # 財宝の種類ごとに2か所ずつ位置を登録する
    treasures = {}

    for i in range(len(TREASURE_TYPES)):
        treasure_name = TREASURE_TYPES[i]

        # 選んだ位置を2か所ずつ財宝の種類に割り当てる
        treasures[treasure_name] = [
            chosen[i * 2],
            chosen[i * 2 + 1]
        ]

    return treasures


# 財宝を回収する関数
def collect_treasure(player, treasures, treasure_discard):

    # プレイヤーの現在位置を取り出す
    position = player["position"]

    # プレイヤーの手札を取り出す
    hand = player["hand"]

    # 財宝の種類ごとに配置場所を確認する
    for treasure_name in list(treasures.keys()):

        # その種類の財宝がある場所を一つずつ確認する
        for treasure_position in treasures[treasure_name]:

            # プレイヤーの現在位置に財宝があるか確認する
            if position == treasure_position:

                # 手札にある同じ種類の財宝カードを数える
                matching_cards = []

                for card in hand:
                    if card["type"] == "treasure":
                        if card["name"] == treasure_name:
                            matching_cards.append(card)

                # 同じ種類の財宝カードが4枚あるか確認する
                if len(matching_cards) < 4:
                    print(treasure_name, "の財宝カードが4枚必要です")
                    return False

                # 財宝カードを4枚手札から取り除く
                for i in range(4):
                    card = matching_cards[i]
                    hand.remove(card)

                    # 取り除いたカードを捨て札に移す
                    treasure_discard.append(card)

                # 回収した種類の財宝をマップから削除する
                del treasures[treasure_name]

                print(treasure_name, "の財宝を回収しました！")
                return True

    # 現在位置に財宝がなかった場合
    print("このマスには財宝がありません")
    return False
