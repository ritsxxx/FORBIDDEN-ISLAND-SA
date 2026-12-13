
'''
# FORBIDDEN ISLAND
# 財宝・特殊カードと水没カードを管理するプログラム
#
# 【カードの種類】
# 1. 財宝・特殊カード
# 2. 水没カード
#
# それぞれ別の山札として管理する
'''

import random

from data import SIZE, TREASURE_TYPES


# ========================================
# 財宝・特殊カードの山札
# ========================================

# 財宝・特殊カードの山札を作る関数
def create_treasure_deck():

    # カードを保存するリスト
    treasure_deck = []

    # 財宝カードを種類ごとに5枚ずつ作る
    for treasure_name in TREASURE_TYPES:

        for i in range(5):

            card = {
                "type": "treasure",
                "name": treasure_name
            }

            treasure_deck.append(card)

    # ヘリコプター・リフトを3枚作る
    for i in range(3):

        card = {
            "type": "special",
            "name": "helicopter"
        }

        treasure_deck.append(card)

    # 土のうを2枚作る
    for i in range(2):

        card = {
            "type": "special",
            "name": "sandbags"
        }

        treasure_deck.append(card)

    # カードをシャッフルする
    random.shuffle(treasure_deck)

    return treasure_deck


# 財宝・特殊カードを1枚引く関数
def draw_treasure_card(treasure_deck, treasure_discard):

    # 山札がなくなった場合
    if len(treasure_deck) == 0:

        # 捨て札がある場合は山札に戻す
        if len(treasure_discard) > 0:

            treasure_deck.extend(treasure_discard)

            # 捨て札を空にする
            treasure_discard.clear()

            # 山札をシャッフルする
            random.shuffle(treasure_deck)

        else:
            return None

    # 山札の一番上からカードを1枚引く
    card = treasure_deck.pop()

    return card


# プレイヤーの手札にカードを加える関数
def add_card(player, card):

    # 手札がまだない場合はリストを作る
    if "hand" not in player:
        player["hand"] = []

    # カードを手札に加える
    player["hand"].append(card)


# 手札からカードを捨てる関数
def discard_card(player, card, treasure_discard):

    # 手札にカードがあるか確認する
    if card in player["hand"]:

        # 手札からカードを取り除く
        player["hand"].remove(card)

        # 財宝・特殊カードの捨て札に加える
        treasure_discard.append(card)

        return True

    return False


# ========================================
# 水没カードの山札
# ========================================

# 水没カードの山札を作る関数
def create_flood_deck():

    # 水没カードを保存するリスト
    flood_deck = []

    # 4×4のすべてのマスに対応するカードを作る
    for row in range(SIZE):

        for col in range(SIZE):

            card = {
                "row": row,
                "col": col
            }

            flood_deck.append(card)

    # カードをシャッフルする
    random.shuffle(flood_deck)

    return flood_deck


# 水没カードを1枚引く関数
def draw_flood_card(flood_deck, flood_discard, drawn_this_turn):

    # 山札がなくなった場合
    if len(flood_deck) == 0:

        # 捨て札からカードを取り出す
        remaining_cards = []
        cards_drawn = []

        for card in flood_discard:

            position = [card["row"], card["col"]]

            # 今のターンに引いたカードは戻さない
            if position in drawn_this_turn:
                cards_drawn.append(card)

            else:
                remaining_cards.append(card)

        # 今のターンに引いたカードを捨て札に残す
        flood_discard.clear()
        flood_discard.extend(cards_drawn)

        # 残りのカードを山札に戻す
        flood_deck.extend(remaining_cards)

        # 山札をシャッフルする
        random.shuffle(flood_deck)

    # 引けるカードがない場合
    if len(flood_deck) == 0:
        return None

    # 山札の一番上からカードを1枚引く
    card = flood_deck.pop()

    # カードの位置を取り出す
    position = [card["row"], card["col"]]

    # 今のターンに引いた位置を記録する
    drawn_this_turn.append(position)

    # 水没カードの捨て札に加える
    flood_discard.append(card)

    return position


# 沈没したマスの水没カードをゲームから取り除く関数
def remove_flood_card(flood_discard, position):

    # 捨て札のカードを一つずつ確認する
    for card in flood_discard:

        card_position = [card["row"], card["col"]]

        # 指定した位置のカードを取り除く
        if card_position == position:

            flood_discard.remove(card)

            return True

    return False


# ========================================
# 水没カードを引く枚数
# ========================================

# ターン数に応じた水没カードの枚数を決める関数
def get_flood_card_count(turn_count):

    # 10ターン目以降は3枚引く
    if turn_count >= 10:
        return 3

    # 1～9ターン目は2枚引く
    else:
        return 2
