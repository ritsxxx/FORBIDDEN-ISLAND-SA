'''
# FORBIDDEN ISLAND
# ゲーム画面やホーム画面を表示するプログラム
'''

import pygame
import sys

from data import NORMAL, FLOODED, SUNK


# ========================================
# Pygameの初期設定
# ========================================

pygame.init()

WIDTH = 1000
HEIGHT = 750

GRID_SIZE = 4

GRID_X = 250
GRID_Y = 120
GRID_WIDTH = 500
GRID_HEIGHT = 450

CELL_WIDTH = GRID_WIDTH // GRID_SIZE
CELL_HEIGHT = GRID_HEIGHT // GRID_SIZE

CELL_GAP = 8

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("FORBIDDEN ISLAND")

clock = pygame.time.Clock()

# フォントは以前の設定のままにする
font = pygame.font.SysFont("Yu Gothic", 22)
small_font = pygame.font.SysFont("Yu Gothic", 17)
large_font = pygame.font.SysFont("Yu Gothic", 38)

title_font = pygame.font.SysFont("Georgia", 76, bold=True)
subtitle_font = pygame.font.SysFont("Georgia", 25, bold=True)

rule_title_font = pygame.font.SysFont("Yu Gothic", 31, bold=True)
rule_font = pygame.font.SysFont("Yu Gothic", 20)
rule_small_font = pygame.font.SysFont("Yu Gothic", 16)


# ========================================
# 画像の読み込み
# ========================================

home_image = pygame.image.load(
    "assets/home.png"
).convert()

book_image = pygame.image.load(
    "assets/book.png"
).convert()

ocean_image = pygame.image.load(
    "assets/ocean.png"
).convert()

island_image = pygame.image.load(
    "assets/island.png"
).convert()

home_image = pygame.transform.scale(home_image, (WIDTH, HEIGHT))
book_image = pygame.transform.scale(book_image, (WIDTH, HEIGHT))
ocean_image = pygame.transform.scale(ocean_image, (WIDTH, HEIGHT))
island_image = pygame.transform.scale(island_image, (WIDTH, HEIGHT))

helicopter_image = pygame.image.load(
    "assets/helicopter.png"
).convert_alpha()

engineer_image = pygame.image.load(
    "assets/engineer.png"
).convert_alpha()

helicopter_image = pygame.transform.smoothscale(
    helicopter_image, (52, 62)
)

engineer_image = pygame.transform.smoothscale(
    engineer_image, (52, 62)
)

treasure_images = {
    "earth": pygame.image.load("assets/earth.png").convert_alpha(),
    "wind": pygame.image.load("assets/wind.png").convert_alpha(),
    "fire": pygame.image.load("assets/fire.png").convert_alpha(),
    "ocean": pygame.image.load("assets/sea.png").convert_alpha()
}

for treasure_name in treasure_images:

    treasure_images[treasure_name] = pygame.transform.smoothscale(
        treasure_images[treasure_name], (42, 42)
    )


# ========================================
# マス目の表示設定
# ========================================

NORMAL_COLOR = (255, 255, 255, 45)
FLOODED_COLOR = (0, 85, 160, 125)
SUNK_COLOR = (40, 40, 40, 180)


# ========================================
# ボタンを描く関数
# ========================================

def draw_button(text, x, y, width, height, font_size=25):

    button_rect = pygame.Rect(x, y, width, height)

    mouse_x, mouse_y = pygame.mouse.get_pos()

    if button_rect.collidepoint(mouse_x, mouse_y):
        button_color = (190, 145, 65)
    else:
        button_color = (90, 58, 30)

    pygame.draw.rect(
        screen, button_color, button_rect, border_radius=8
    )

    pygame.draw.rect(
        screen, (230, 195, 125), button_rect,
        2, border_radius=8
    )

    button_font = pygame.font.SysFont(
        "Yu Gothic", font_size, bold=True
    )

    button_text = button_font.render(
        text, True, (255, 245, 220)
    )

    button_text_rect = button_text.get_rect(
        center=button_rect.center
    )

    screen.blit(button_text, button_text_rect)

    return button_rect


# ========================================
# ホーム画面
# ========================================

def show_home():

    start_button = pygame.Rect(350, 500, 300, 65)
    rules_button = pygame.Rect(350, 585, 300, 55)

    while True:

        screen.blit(home_image, (0, 0))

        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 95))
        screen.blit(overlay, (0, 0))

        title_text = title_font.render(
            "FORBIDDEN ISLAND", True, (239, 204, 135)
        )

        title_rect = title_text.get_rect(
            center=(WIDTH // 2, 170)
        )

        screen.blit(title_text, title_rect)

        subtitle_text = subtitle_font.render(
            "THE ADVENTURE BEGINS", True, (255, 240, 210)
        )

        subtitle_rect = subtitle_text.get_rect(
            center=(WIDTH // 2, 235)
        )

        screen.blit(subtitle_text, subtitle_rect)

        draw_button("START GAME", 350, 500, 300, 65)
        draw_button("HOW TO PLAY", 350, 585, 300, 55)

        enter_text = small_font.render(
            "PRESS ENTER TO START", True, (255, 245, 220)
        )

        enter_rect = enter_text.get_rect(
            center=(WIDTH // 2, 680)
        )

        screen.blit(enter_text, enter_rect)

        pygame.display.flip()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return "quit"

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_RETURN:
                    return "start"

                elif event.key == pygame.K_h:
                    return "rules"

                elif event.key == pygame.K_ESCAPE:
                    return "quit"

            if event.type == pygame.MOUSEBUTTONDOWN:

                if event.button == 1:

                    if start_button.collidepoint(event.pos):
                        return "start"

                    elif rules_button.collidepoint(event.pos):
                        return "rules"

        clock.tick(30)


# ========================================
# ルール画面
# ========================================

def show_rules(from_game=False):

    rule_pages = [

        {
            "title": "RULE 1 : OBJECTIVE",
            "lines": [
                "あなたたちの目的は、沈みゆく島から脱出することです。",
                "",
                "島に隠された4種類の財宝をすべて回収しましょう。",
                "",
                "財宝を集めたら、2人とも脱出口へ向かいます。",
                "",
                "島が完全に沈む前に、2人で協力して脱出しましょう！"
            ]
        },

        {
            "title": "RULE 2 : CHARACTERS",
            "lines": [
                "【エンジニア】",
                "W・A・S・Dキーで上下左右に移動します。",
                "Rキーで修復モードになり、マスを左クリックします。",
                "自分のマスと周囲8マスを修復できます。",
                "1回の修復行動で最大2マスまで修復できます。",
                "",
                "【パイロット】",
                "移動したいマスを左クリックします。",
                "自分のマスと上下左右のマスを修復できます。",
                "修復1回につき1アクションを使います。"
            ]
        },

        {
            "title": "RULE 3 : ACTIONS",
            "lines": [
                "各プレイヤーは自分のターンに3回行動できます。",
                "",
                "【移動】",
                "エンジニアはW・A・S・Dキーで移動します。",
                "パイロットは移動先を左クリックします。",
                "",
                "【修復】",
                "Rキーで修復モードに切り替え、マスを左クリックします。",
                "",
                "【財宝回収】",
                "財宝のあるマスでCキーを押します。"
            ]
        },

        {
            "title": "RULE 4 : CARDS",
            "lines": [
                "ゲーム開始時、2人にカードが2枚ずつ配られます。",
                "",
                "行動が3回終わると、カードを2枚引きます。",
                "",
                "手札は最大5枚まで持つことができます。",
                "6枚以上になった場合は、5枚になるまで捨てます。",
                "",
                "【カード交換】",
                "2人が同じマスにいるとき、Tキーで交換できます。",
                "お互いにカードを1枚ずつ選んで交換します。",
                "カード交換には1アクションを使います。"
            ]
        },

        {
            "title": "CARD GUIDE",
            "lines": [
                "財宝カード4種類と特殊カード2種類です。",
                "",
                "財宝カードは、対応する財宝を集めるために使います。",
                "特殊カードは、ゲーム中に使用できます。"
            ]
        },

        {
            "title": "RULE 5 : FLOOD",
            "lines": [
                "プレイヤーの行動が3回終わると、島が水没します。",
                "",
                "1～9ターン目は水没カードを2枚引きます。",
                "10ターン目以降は水没カードを3枚引きます。",
                "",
                "水没したマスは青く表示されます。",
                "さらに水没すると、そのマスは沈没します。",
                "",
                "沈没したマスは修復できません。"
            ]
        },

        {
            "title": "RULE 6 : WIN OR LOSE",
            "lines": [
                "【勝利条件】",
                "4種類の財宝をすべて回収すること。",
                "2人とも脱出口に到着すること。",
                "どちらか1人がヘリコプターカードを持っていること。",
                "",
                "【敗北条件】",
                "・脱出口が沈没する。",
                "・プレイヤーがいるマスが沈没する。",
                "・未回収の財宝があるマスが沈没する。",
                "",
                "2人で協力して、無事に島から脱出しましょう！"
            ]
        }
    ]

    page = 0

    while True:

        screen.blit(book_image, (0, 0))

        current_page = rule_pages[page]

        title_text = rule_title_font.render(
            current_page["title"], True, (75, 43, 20)
        )

        title_rect = title_text.get_rect(
            center=(WIDTH // 2, 225)
        )

        screen.blit(title_text, title_rect)

        line_y = 285

        for line in current_page["lines"]:

            line_text = rule_font.render(
                line, True, (75, 48, 25)
            )

            line_rect = line_text.get_rect(
                center=(WIDTH // 2, line_y)
            )

            screen.blit(line_text, line_rect)

            line_y += 35

        # CARD GUIDEのページだけカード画像を表示する
        if current_page["title"] == "CARD GUIDE":

            guide_cards = [
                ("EARTH", treasure_images["earth"], 330, 430),
                ("WIND", treasure_images["wind"], 500, 430),
                ("FIRE", treasure_images["fire"], 670, 430),
                ("OCEAN", treasure_images["ocean"], 330, 540),
                ("HELICOPTER", helicopter_image, 500, 540),
                ("SANDBAGS", engineer_image, 670, 540)
            ]

            for card_name, card_image, card_x, card_y in guide_cards:

                guide_rect = pygame.Rect(
                    card_x - 48, card_y - 43, 96, 86
                )

                pygame.draw.rect(
                    screen, (125, 125, 125),
                    guide_rect, border_radius=8
                )

                pygame.draw.rect(
                    screen, (210, 210, 210),
                    guide_rect, 2, border_radius=8
                )

                guide_image = pygame.transform.smoothscale(
                    card_image, (45, 45)
                )

                guide_image_rect = guide_image.get_rect(
                    center=(card_x, card_y - 12)
                )

                screen.blit(guide_image, guide_image_rect)

                guide_name = small_font.render(
                    card_name, True, (255, 245, 220)
                )

                guide_name_rect = guide_name.get_rect(
                    center=(card_x, card_y + 27)
                )

                screen.blit(guide_name, guide_name_rect)

        page_text = rule_small_font.render(
            str(page + 1) + " / " + str(len(rule_pages)),
            True, (90, 60, 35)
        )

        page_rect = page_text.get_rect(
            center=(WIDTH // 2, 620)
        )

        screen.blit(page_text, page_rect)

        if page > 0:
            draw_button("PREVIOUS", 200, 665, 180, 50, 18)

        if page < len(rule_pages) - 1:
            draw_button("NEXT", 620, 665, 180, 50, 18)

        if from_game:
            draw_button("RETURN TO GAME", 390, 665, 220, 50, 17)
        else:
            draw_button("HOME", 420, 665, 160, 50, 18)

            if page == len(rule_pages) - 1:
                draw_button("START GAME", 810, 665, 160, 50, 16)

        pygame.display.flip()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return "quit"

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_RIGHT:
                    if page < len(rule_pages) - 1:
                        page += 1

                elif event.key == pygame.K_LEFT:
                    if page > 0:
                        page -= 1

                elif event.key == pygame.K_RETURN:
                    if from_game:
                        return "resume"
                    else:
                        return "start"

                elif event.key == pygame.K_ESCAPE:
                    if from_game:
                        return "resume"
                    else:
                        return "home"

            if event.type == pygame.MOUSEBUTTONDOWN:

                if event.button == 1:

                    mouse_x, mouse_y = event.pos

                    if 200 <= mouse_x <= 380 and 665 <= mouse_y <= 715:
                        if page > 0:
                            page -= 1

                    elif 620 <= mouse_x <= 800 and 665 <= mouse_y <= 715:
                        if page < len(rule_pages) - 1:
                            page += 1

                    elif from_game:
                        if 390 <= mouse_x <= 610 and 665 <= mouse_y <= 715:
                            return "resume"

                    else:
                        if 420 <= mouse_x <= 580 and 665 <= mouse_y <= 715:
                            return "home"

                        if (page == len(rule_pages) - 1 and
                                810 <= mouse_x <= 970 and
                                665 <= mouse_y <= 715):
                            return "start"

        clock.tick(30)


# ========================================
# イベント画面
# ========================================

def show_event(title, message):

    while True:

        # イベント画面はルール説明と同じ本の画像にする
        screen.blit(book_image, (0, 0))

        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 175))
        screen.blit(overlay, (0, 0))

        title_text = large_font.render(
            title, True, (255, 220, 150)
        )

        title_rect = title_text.get_rect(
            center=(WIDTH // 2, 290)
        )

        screen.blit(title_text, title_rect)

        message_text = font.render(
            message, True, (255, 255, 255)
        )

        message_rect = message_text.get_rect(
            center=(WIDTH // 2, 375)
        )

        screen.blit(message_text, message_rect)

        draw_button("CONTINUE", 390, 490, 220, 60, 22)

        hint_text = small_font.render(
            "クリックまたは ENTER キーで進む",
            True, (240, 240, 240)
        )

        hint_rect = hint_text.get_rect(
            center=(WIDTH // 2, 590)
        )

        screen.blit(hint_text, hint_rect)

        pygame.display.flip()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return "quit"

            if event.type == pygame.KEYDOWN:

                if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    return "continue"

            if event.type == pygame.MOUSEBUTTONDOWN:

                if event.button == 1:
                    return "continue"

        clock.tick(30)


# ========================================
# マス目の位置を調べる関数
# ========================================

def get_tile_position(mouse_x, mouse_y):

    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):

            x = GRID_X + col * CELL_WIDTH
            y = GRID_Y + row * CELL_HEIGHT

            tile_width = CELL_WIDTH - CELL_GAP
            tile_height = CELL_HEIGHT - CELL_GAP

            if (x <= mouse_x <= x + tile_width and
                    y <= mouse_y <= y + tile_height):

                return row, col

    return None, None


# ========================================
# マス目を描く関数
# ========================================

def draw_tiles(island):

    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):

            x = GRID_X + col * CELL_WIDTH
            y = GRID_Y + row * CELL_HEIGHT

            tile_width = CELL_WIDTH - CELL_GAP
            tile_height = CELL_HEIGHT - CELL_GAP

            tile_surface = pygame.Surface(
                (tile_width, tile_height), pygame.SRCALPHA
            )

            if island[row][col] == NORMAL:
                tile_color = NORMAL_COLOR

            elif island[row][col] == FLOODED:
                tile_color = FLOODED_COLOR

            else:
                tile_color = SUNK_COLOR

            pygame.draw.rect(
                tile_surface, tile_color,
                (0, 0, tile_width, tile_height),
                border_radius=12
            )

            pygame.draw.rect(
                tile_surface, (220, 245, 255, 180),
                (0, 0, tile_width, tile_height),
                2, border_radius=12
            )

            screen.blit(tile_surface, (x, y))


# ========================================
# 財宝と脱出口を描く関数
# ========================================

def draw_treasures(treasures, exit_position):

    for treasure_name in treasures:

        for position in treasures[treasure_name]:

            row = position[0]
            col = position[1]

            x = GRID_X + col * CELL_WIDTH + 6
            y = GRID_Y + row * CELL_HEIGHT + CELL_HEIGHT - 50

            treasure_image = treasure_images[treasure_name]

            screen.blit(treasure_image, (x, y))

    exit_row = exit_position[0]
    exit_col = exit_position[1]

    exit_x = GRID_X + exit_col * CELL_WIDTH + CELL_WIDTH - 30
    exit_y = GRID_Y + exit_row * CELL_HEIGHT + 25

    pygame.draw.rect(
        screen, (255, 255, 255),
        (exit_x - 22, exit_y - 15, 44, 30)
    )

    pygame.draw.rect(
        screen, (200, 30, 30),
        (exit_x - 22, exit_y - 15, 44, 30), 3
    )

    exit_text = small_font.render("出口", True, (180, 0, 0))
    exit_rect = exit_text.get_rect(center=(exit_x, exit_y))
    screen.blit(exit_text, exit_rect)


# ========================================
# プレイヤーを描く関数
# ========================================

def draw_players(players):

    engineer_position = players[0]["position"]
    pilot_position = players[1]["position"]

    engineer_row = engineer_position[0]
    engineer_col = engineer_position[1]

    pilot_row = pilot_position[0]
    pilot_col = pilot_position[1]

    # 2人が同じマスにいる場合
    if engineer_position == pilot_position:

        tile_x = GRID_X + engineer_col * CELL_WIDTH
        tile_y = GRID_Y + engineer_row * CELL_HEIGHT

        # エンジニアを左側に表示する
        engineer_x = tile_x + CELL_WIDTH // 2 - 48

        # パイロットを右側に表示する
        helicopter_x = tile_x + CELL_WIDTH // 2 + 4

        player_y = tile_y + (CELL_HEIGHT - 62) // 2

    else:

        engineer_x = (
            GRID_X + engineer_col * CELL_WIDTH
            + (CELL_WIDTH - 52) // 2
        )

        engineer_y = (
            GRID_Y + engineer_row * CELL_HEIGHT
            + (CELL_HEIGHT - 62) // 2
        )

        helicopter_x = (
            GRID_X + pilot_col * CELL_WIDTH
            + (CELL_WIDTH - 52) // 2
        )

        helicopter_y = (
            GRID_Y + pilot_row * CELL_HEIGHT
            + (CELL_HEIGHT - 62) // 2
        )

        player_y = None

    if player_y is not None:

        screen.blit(engineer_image, (engineer_x, player_y))
        screen.blit(helicopter_image, (helicopter_x, player_y))

    else:

        screen.blit(engineer_image, (engineer_x, engineer_y))
        screen.blit(helicopter_image, (helicopter_x, helicopter_y))


# ========================================
# 手札カードの表示位置
# ========================================

def get_hand_card_rects(hand, player_index):

    card_rects = []

    if player_index == 0:
        start_x = 15
    else:
        start_x = 790

    card_width = 195
    card_height = 78
    card_gap = 8

    for i in range(len(hand)):

        card_y = 145 + i * (card_height + card_gap)

        card_rect = pygame.Rect(
            start_x, card_y, card_width, card_height
        )

        card_rects.append(card_rect)

    return card_rects


# ========================================
# カードの画像を取得する関数
# ========================================

def get_card_image(card_name):

    # 財宝カードの場合
    if card_name in treasure_images:
        return treasure_images[card_name]

    # ヘリコプターカードの場合
    elif card_name == "helicopter":
        return helicopter_image

    # サンドバッグカードの場合
    elif card_name == "sandbags":
        return engineer_image

    return None


# ========================================
# カードの画像と灰色の枠を描く関数
# ========================================

def draw_card_image(card_name, card_rect):

    card_image = get_card_image(card_name)

    if card_image is None:
        return

    # 画像より少し大きい灰色の枠
    frame_size = 66

    # カード画像の大きさ
    image_size = 54

    # 灰色の枠をカードの左側に配置する
    frame_rect = pygame.Rect(
        card_rect.x + 8,
        card_rect.y + 6,
        frame_size,
        frame_size
    )

    pygame.draw.rect(
        screen,
        (125, 125, 125),
        frame_rect,
        border_radius=7
    )

    pygame.draw.rect(
        screen,
        (210, 210, 210),
        frame_rect,
        2,
        border_radius=7
    )

    # カード画像を指定した大きさにする
    resized_image = pygame.transform.smoothscale(
        card_image, (image_size, image_size)
    )

    # 画像を灰色の枠の中央に配置する
    image_rect = resized_image.get_rect(
        center=frame_rect.center
    )

    screen.blit(resized_image, image_rect)

    # カード名を英語で表示する
    card_names = {
        "earth": "EARTH",
        "wind": "WIND",
        "fire": "FIRE",
        "ocean": "OCEAN",
        "helicopter": "HELICOPTER",
        "sandbags": "SANDBAGS"
    }

    display_name = card_names.get(card_name, card_name.upper())

    name_text = small_font.render(
        display_name, True, (255, 245, 220)
    )

    name_rect = name_text.get_rect(
        midleft=(frame_rect.right + 8, card_rect.centery)
    )

    screen.blit(name_text, name_rect)


# ========================================
# 手札を描く関数
# ========================================

def draw_hands(players, turn, mode):

    for player_index in range(len(players)):

        player = players[player_index]
        hand = player.get("hand", [])

        if player_index == 0:
            title = "ENGINEER"
            title_x = 15
        else:
            title = "PILOT"
            title_x = 790

        title_color = (255, 225, 150)

        title_text = small_font.render(
            title + " HAND", True, title_color
        )

        screen.blit(title_text, (title_x, 105))

        card_rects = get_hand_card_rects(hand, player_index)

        for i, card in enumerate(hand):

            card_rect = card_rects[i]

            if player_index == turn:
                card_color = (70, 83, 95)
                border_color = (255, 220, 140)
            else:
                card_color = (45, 55, 65)
                border_color = (170, 170, 170)

            # カード全体の背景
            pygame.draw.rect(
                screen, card_color, card_rect, border_radius=8
            )

            pygame.draw.rect(
                screen, border_color, card_rect,
                2, border_radius=8
            )

            # カードの画像と名前を表示する
            card_name = card.get("name", "")

            draw_card_image(card_name, card_rect)

        if len(hand) == 0:

            no_card_text = small_font.render(
                "手札なし", True, (220, 220, 220)
            )

            screen.blit(no_card_text, (title_x, 145))


# ========================================
# ゲーム情報を表示する関数
# ========================================

def mation(players, treasures, turn, actions,
           repairs, message, mode):

    info_surface = pygame.Surface((WIDTH, 130), pygame.SRCALPHA)
    info_surface.fill((0, 0, 0, 175))
    screen.blit(info_surface, (0, 620))

    player = players[turn]

    turn_text = font.render(
        player["name"] + "のターン", True, (255, 255, 255)
    )

    screen.blit(turn_text, (40, 625))

    action_text = font.render(
        "残りアクション：" + str(3 - actions),
        True, (255, 255, 255)
    )

    screen.blit(action_text, (300, 625))

    # 回収した財宝の数を表示
    treasure_text = font.render(
        "回収した財宝：" + str(4 - len(treasures)) + " / 4",
        True, (255, 255, 255)
    )

    treasure_rect = treasure_text.get_rect(
        topleft=(600, 625)
    )

    screen.blit(treasure_text, treasure_rect)

    # 回収済みの財宝カード画像を文字の横に表示
    collected_treasures = []

    for treasure_name in treasure_images:

        if treasure_name not in treasures:
            collected_treasures.append(treasure_name)

    treasure_x = treasure_rect.right + 8

    for treasure_name in collected_treasures:

        collected_image = pygame.transform.smoothscale(
            treasure_images[treasure_name],
            (30, 30)
        )

        screen.blit(
            collected_image,
            (treasure_x, 625)
        )

        treasure_x += 34

    message_text = small_font.render(
        message, True, (255, 230, 170)
    )

    screen.blit(message_text, (40, 660))

    if mode == "repair":

        instruction = "修復するマスを左クリックしてください　Esc：解除"

    elif mode == "trade_give":

        instruction = "渡すカードをクリック、または数字キーで選択　Esc：キャンセル"

    elif mode == "trade_receive":

        instruction = "受け取るカードをクリック、または数字キーで選択　Esc：キャンセル"

    elif mode == "discard":

        instruction = "捨てるカードをクリック、または数字キーで選択してください"

    elif mode == "helicopter_move":

        instruction = "ヘリコプターの移動先を左クリックしてください"

    elif mode == "sandbags_repair":

        instruction = "修復する水没マスを左クリックしてください"

    elif mode == "helicopter_target":

        instruction = "1：自分　2：相手　3：2人とも"

    elif player["role"] == "engineer":

        instruction = "WASD：移動　R：修復　C：財宝回収　T：カード交換　V：特殊カード"

    else:

        instruction = "左クリック：移動　R：修復　C：財宝回収　T：カード交換　V：特殊カード"

    instruction_text = small_font.render(
        instruction, True, (255, 255, 255)
    )

    screen.blit(instruction_text, (40, 694))


# ========================================
# ルールボタンを描く関数
# ========================================

def draw_help_button():

    button_rect = pygame.Rect(935, 20, 45, 45)

    mouse_x, mouse_y = pygame.mouse.get_pos()

    if button_rect.collidepoint(mouse_x, mouse_y):
        color = (190, 145, 65)
    else:
        color = (90, 58, 30)

    pygame.draw.circle(
        screen, color, button_rect.center, 22
    )

    pygame.draw.circle(
        screen, (255, 230, 170), button_rect.center, 22, 2
    )

    question_text = large_font.render(
        "?", True, (255, 255, 255)
    )

    question_rect = question_text.get_rect(
        center=button_rect.center
    )

    screen.blit(question_text, question_rect)

    return button_rect


# ========================================
# ゲーム画面を表示する関数
# ========================================

def draw_screen(island, players, treasures, exit_position,
                turn, actions, repairs, message, mode,
                game_over=False):

    # ゲーム中の背景は今までどおり島の画像にする
    screen.blit(ocean_image, (0, 0))
    screen.blit(island_image, (0, 0))

    draw_tiles(island)

    draw_treasures(treasures, exit_position)

    draw_players(players)

    draw_hands(players, turn, mode)

    mation(
        players, treasures, turn, actions,
        repairs, message, mode
    )

    draw_help_button()

    if game_over:

        overlay = pygame.Surface(
            (WIDTH, HEIGHT), pygame.SRCALPHA
        )

        overlay.fill((0, 0, 0, 150))
        screen.blit(overlay, (0, 0))

        if message == "おめでとう！ゲームクリア！":
            result_text = "GAME CLEAR!"
        else:
            result_text = "GAME OVER"

        result_surface = large_font.render(
            result_text, True, (255, 255, 255)
        )

        result_rect = result_surface.get_rect(
            center=(WIDTH // 2, HEIGHT // 2)
        )

        screen.blit(result_surface, result_rect)

    pygame.display.flip()


# ========================================
# キーボードやマウスの操作を受け取る関数
# ========================================

def get_action(player, mode, players=None, turn=0):

    while True:

        event = pygame.event.wait()

        if event.type == pygame.QUIT:
            return "quit", None, None

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE and mode == "repair":
                return "cancel_repair", None, None

            if event.key == pygame.K_ESCAPE and mode in (
                    "trade_give", "trade_receive"):
                return "cancel_trade", None, None

            if event.key == pygame.K_ESCAPE and mode in (
                    "special_select",
                    "helicopter_target",
                    "helicopter_move",
                    "sandbags_repair"):
                return "cancel_special", None, None

            if mode == "helicopter_target":

                if event.key == pygame.K_1:
                    return "helicopter_targets", 1, None

                elif event.key == pygame.K_2:
                    return "helicopter_targets", 2, None

                elif event.key == pygame.K_3:
                    return "helicopter_targets", 3, None

            if mode in (
                "trade_give",
                "trade_receive",
                "discard",
                "special_select"
            ):

                if mode == "trade_receive" and players is not None:
                    target_index = (turn + 1) % 2
                else:
                    target_index = turn

                target_player = players[target_index]
                hand = target_player.get("hand", [])

                if mode == "special_select":

                    selectable_cards = []

                    for i, card in enumerate(hand):

                        if card.get("name") in ("helicopter", "sandbags"):
                            selectable_cards.append(i)

                else:
                    selectable_cards = list(range(len(hand)))

                if pygame.K_1 <= event.key <= pygame.K_9:

                    selected_number = event.key - pygame.K_1

                    if selected_number < len(selectable_cards):

                        card_index = selectable_cards[selected_number]

                        return "select_card", card_index, None

            elif mode == "move":

                if event.key == pygame.K_c:
                    return "collect", None, None

                elif event.key == pygame.K_r:
                    return "repair_mode", None, None

                elif event.key == pygame.K_t:
                    return "trade_mode", None, None

                elif event.key == pygame.K_v:
                    return "special_mode", None, None

                if player["role"] == "engineer":

                    if event.key == pygame.K_w:
                        return "move_engineer", "w", None

                    elif event.key == pygame.K_s:
                        return "move_engineer", "s", None

                    elif event.key == pygame.K_a:
                        return "move_engineer", "a", None

                    elif event.key == pygame.K_d:
                        return "move_engineer", "d", None

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                mouse_x, mouse_y = event.pos

                # 右上の「？」ボタン
                help_rect = pygame.Rect(935, 20, 45, 45)

                if help_rect.collidepoint(mouse_x, mouse_y):
                    return "show_rules", None, None

                if mode in (
                    "trade_give",
                    "trade_receive",
                    "discard",
                    "special_select"
                ):

                    if mode == "trade_receive" and players is not None:
                        target_index = (turn + 1) % 2
                    else:
                        target_index = turn

                    target_player = players[target_index]
                    hand = target_player.get("hand", [])

                    if mode == "special_select":

                        selectable_cards = []

                        for i, card in enumerate(hand):

                            if card.get("name") in ("helicopter", "sandbags"):
                                selectable_cards.append(i)

                    else:
                        selectable_cards = list(range(len(hand)))

                    card_rects = get_hand_card_rects(
                        hand, target_index
                    )

                    for card_index in selectable_cards:

                        if card_rects[card_index].collidepoint(
                                mouse_x, mouse_y):

                            return "select_card", card_index, None

                elif mode in ("helicopter_move", "sandbags_repair"):

                    row, col = get_tile_position(mouse_x, mouse_y)

                    if row is not None and col is not None:

                        if mode == "helicopter_move":
                            return "helicopter_move", row, col

                        else:
                            return "sandbags_repair", row, col

                else:

                    row, col = get_tile_position(mouse_x, mouse_y)

                    if row is not None and col is not None:

                        if mode == "repair":
                            return "repair", row, col

                        elif player["role"] == "pilot" and mode == "move":
                            return "move_pilot", row, col


# ========================================
# Pygameを終了する関数
# ========================================

def close_screen():
    pygame.quit()
    sys.exit()
