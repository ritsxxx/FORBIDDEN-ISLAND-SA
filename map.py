"""
・4x4マップ(island)の作成
・マップ・プレイヤー・財宝・脱出口をウィンドウに描画
・財宝は4種類(色違い)で、1種類につき2か所ずつ

【共通ルール(全員で決めたもの)】
  ・位置は [行, 列] で管理する(左上が [0, 0])
  ・マスの状態は NORMAL = 0, FLOODED = 1, SUNK = 2
  ・island は island[行][列] で状態を取り出せる 4x4 の2次元リスト
  ・財宝は 「種類名 → 2か所の位置」の辞書で管理する
        treasures = {
            "earth": [[行,列], [行,列]],   # 大地の石(茶)
            "wind":  [[行,列], [行,列]],   # 風の像  (黄)
            "fire":  [[行,列], [行,列]],   # 炎の水晶(赤)
            "ocean": [[行,列], [行,列]],   # 大海の聖杯(紫)
        }
    回収した財宝は、辞書からその種類を削除する(del treasures["fire"] など)と
    画面からも消える。

【他の担当者の使い方】
  from map import NORMAL, FLOODED, SUNK, SIZE, TREASURE_TYPES
  from map import create_island, create_treasures, draw_map, keep_open

  island = create_island()
  exit_pos = [0, 0]
  treasures = create_treasures(exit_pos)       # 8か所をランダム配置(使わなくてもOK)
  players = {"engineer": [0, 0], "pilot": [3, 3]}
  draw_map(island, players, treasures, exit_pos, message="1ターン目")

  ※ draw_map() は「描いてすぐ戻る」ので、input() を使ったターン制ループの
    途中で何度呼んでもOK。ゲーム終了時に keep_open() を呼ぶと、
    ウィンドウを閉じるまで表示したままにできる。
"""

# 機能をインポート
import random
import tkinter as tk # マップを別ウィンドウに表示するためのもの

# 共通定数
NORMAL = 0    # 通常
FLOODED = 1   # 水没
SUNK = 2      # 沈没
SIZE = 4      # マップの大きさ (4x4)

# 財宝の種類(名前で管理する)
TREASURE_TYPES = ["earth", "wind", "fire", "ocean"]

# 表示設定
CELL = 120            # 1マスの大きさ(ピクセル)
MARGIN = 30           # 外側の余白
INFO_H = 110          # 下の説明欄の高さ
FONT = "TkDefaultFont"

STATE_TEXT = {NORMAL: "通常", FLOODED: "水没", SUNK: "沈没"}
STATE_COLOR = {NORMAL: "#9fd18b", FLOODED: "#7fb6e6", SUNK: "#1b2a49"}
STATE_TEXT_COLOR = {NORMAL: "#1e4d1e", FLOODED: "#0d3a66", SUNK: "#ffffff"}
PLAYER_COLOR = {"engineer": "#ff8c1a", "pilot": "#e0457b"}
PLAYER_LABEL = {"engineer": "E", "pilot": "P"}

# 財宝ごとの (日本語名, 1文字表示, 色, 文字色)  ※色を変えたいときはここを編集
TREASURE_STYLE = {
    "earth": ("大地の石", "地", "#8b5a2b", "#ffffff"),
    "wind":  ("風の像",   "風", "#ffd700", "#4a3b00"),
    "fire":  ("炎の水晶", "炎", "#e03131", "#ffffff"),
    "ocean": ("大海の聖杯", "海", "#8e44ad", "#ffffff"),
}
UNKNOWN_STYLE = ("財宝", "宝", "#bbbbbb", "#222222")   # 種類が分からない財宝用

# tkinterのウィンドウ(最初の draw_map で作られる)
_root = None
_canvas = None
_overlay_callback = None  # テロップが消えた後に実行する処理


# マップを作る関数
def create_island():
    return [[NORMAL for _ in range(SIZE)] for _ in range(SIZE)] # 通常のマスを4×4で並べる

# 財宝を管理する関数
def create_treasures(exit_pos=None):
    
    cells = [[r, c] for r in range(SIZE) for c in range(SIZE)] # 4×4のマスを作る

    if exit_pos is not None: # 脱出口（ヘリポート）の位置は省く
        cells = [p for p in cells if p != list(exit_pos)]

    chosen = random.sample(cells, len(TREASURE_TYPES) * 2) # 財宝を8か所をランダムに選ぶ

    return {name: [chosen[i * 2], chosen[i * 2 + 1]] # 財宝の種類ごとに位置を保存
            for i, name in enumerate(TREASURE_TYPES)}

'''
例  "earth": [[0, 1], [2, 3]],
    "wind": [[1, 0], [3, 2]],
    "fire": [[0, 2], [2, 1]],
    "ocean": [[1, 3], [3, 0]]
'''

'''ウィンドウ関連（３つ）'''
# ウィンドウを作る関数
def _ensure_window():
    global _root, _canvas # 関数の外側にある_root と _canvas をこの関数で変更できるようにする

    if _root is not None: # ウィンドウが既に作られていたら（None ではなかったら）関数を終了する
        return
    
    _root = tk.Tk() # ウィンドウを作成
    _root.title("Forbidden Island") # タイトルを表示
    width = MARGIN * 2 + CELL * SIZE # 横幅 = 左右の余白×2 + マス4個分
    height = MARGIN * 2 + CELL * SIZE + INFO_H # +説明欄分も加えておく
    _canvas = tk.Canvas(_root, width=width, height=height, bg="#f4f1e8", highlightthickness=0) # マップを描くための場所を作る
    # bg="#f4f1e8" ：背景色 / highlightthickness=0 ：外枠（外側の強調線）なし
    _canvas.pack() # 作ったものをウィンドウの中に配置する
    _root.protocol("WM_DELETE_WINDOW", close_window) # ウィンドウの✖ボタンが押されるとclose_windowが実行される


# ウィンドウを閉じる関数
def close_window():
    global _root, _canvas
    if _root is not None:
        try:
            _root.destroy()
        except tk.TclError:
            pass
    _root = None
    _canvas = None

# ウィンドウを表示し続ける関数
def keep_open():
    if _root is not None:
        _root.mainloop() # ウィンドウを閉じるまで表示し続ける(ゲーム終了時に使う)



'''プレイヤー財宝情報関連'''
# プレイヤーの位置情報を整理する関数
def _player_positions(players):
    """
    players を [("engineer", (行, 列)), ("pilot", (行, 列))] にそろえる。
    以下のどの形でも受け付ける(結合時のズレ対策)。
      ・辞書        : {"engineer": [行, 列], "pilot": [行, 列]}
      ・位置リスト  : [[行, 列], [行, 列]]  (0番目=エンジニア, 1番目=パイロット)
      ・辞書リスト  : [{"name": ..., "role": "engineer", "position": [行, 列]}, ...]
    """
    if players is None:
        return []
    if isinstance(players, dict):
        return [(name, (pos[0], pos[1])) for name, pos in players.items()]

    result = []
    for default_name, p in zip(["engineer", "pilot"], players):
        if isinstance(p, dict):
            role = p.get("role", default_name)
            pos = p.get("position", [0, 0])
            result.append((role, (pos[0], pos[1])))
        else:
            result.append((default_name, (p[0], p[1])))
    return result


def _type_name(t):
    """財宝の種類を名前にそろえる(0〜3の番号でも受け付ける)。"""
    if isinstance(t, int) and 0 <= t < len(TREASURE_TYPES):
        return TREASURE_TYPES[t]
    return t


def _treasure_positions(treasures):
    """
    treasures を [(種類名, 行, 列), ...] にそろえる。
    次のどちらの形でも受け付ける。
      ・辞書  : {"fire": [[行,列], [行,列]], ...}   ← 基本の形
      ・リスト: [[行, 列, 種類], ...]  /  [[行, 列], ...]
    """
    result = []
    if not treasures:
        return result
    if isinstance(treasures, dict):
        for name, positions in treasures.items():
            for pos in positions:
                result.append((_type_name(name), pos[0], pos[1]))
    else:
        for idx, item in enumerate(treasures):
            if len(item) >= 3:
                result.append((_type_name(item[2]), item[0], item[1]))
            else:
                name = TREASURE_TYPES[idx % len(TREASURE_TYPES)]
                result.append((name, item[0], item[1]))
    return result


# マップを描画する関数
def _draw_cell(r, c, state):
    x = MARGIN + c * CELL
    y = MARGIN + r * CELL
    _canvas.create_rectangle(x, y, x + CELL, y + CELL,
                             fill=STATE_COLOR.get(state, "#cccccc"),
                             outline="#333333", width=2)
    color = STATE_TEXT_COLOR.get(state, "#000000")
    _canvas.create_text(x + 6, y + 6, anchor="nw", fill=color,
                        text=STATE_TEXT.get(state, "?"), font=(FONT, 11, "bold"))
    _canvas.create_text(x + CELL - 6, y + 6, anchor="ne", fill=color,
                        text=f"({r},{c})", font=(FONT, 8))


def _diamond(cx, cy, s, name, outline_width=2):
    """財宝の菱形を描く(マス内・凡例の両方で使う)。"""
    _, label, color, text_color = TREASURE_STYLE.get(name, UNKNOWN_STYLE)
    _canvas.create_polygon(cx, cy - s, cx + s, cy, cx, cy + s, cx - s, cy,
                           fill=color, outline="#ffffff", width=outline_width)
    _canvas.create_text(cx, cy, text=label, fill=text_color,
                        font=(FONT, max(8, s // 2 + 1), "bold"))


def _draw_treasure(r, c, name):
    cx = MARGIN + c * CELL + 32
    cy = MARGIN + r * CELL + 58
    _diamond(cx, cy, 18, name)


def _draw_exit(r, c):
    cx = MARGIN + c * CELL + 88
    cy = MARGIN + r * CELL + 58
    s = 16
    _canvas.create_rectangle(cx - s, cy - s, cx + s, cy + s,
                             fill="#ffffff", outline="#cc0000", width=3)
    _canvas.create_text(cx, cy, text="出口", font=(FONT, 9, "bold"), fill="#cc0000")


def _draw_player(r, c, name):
    # エンジニアは左下、パイロットは右下に描く(同じマスでも重ならない)
    cx = MARGIN + c * CELL + (32 if name == "engineer" else 88)
    cy = MARGIN + r * CELL + 94
    rad = 14
    _canvas.create_oval(cx - rad, cy - rad, cx + rad, cy + rad,
                        fill=PLAYER_COLOR.get(name, "#888888"),
                        outline="#ffffff", width=2)
    _canvas.create_text(cx, cy, text=PLAYER_LABEL.get(name, "?"),
                        font=(FONT, 12, "bold"), fill="#ffffff")


def _draw_info(message):
    base_y = MARGIN * 2 + CELL * SIZE - MARGIN + 10
    if message:
        _canvas.create_text(MARGIN, base_y, anchor="nw", text=message,
                            font=(FONT, 13, "bold"), fill="#222222")
    # 財宝の凡例(色と名前)
    legend_y = base_y + 42
    for i, name in enumerate(TREASURE_TYPES):
        jp_name = TREASURE_STYLE[name][0]
        lx = MARGIN + 14 + i * 120
        _diamond(lx, legend_y, 12, name, outline_width=1)
        _canvas.create_text(lx + 18, legend_y, anchor="w", text=jp_name,
                            font=(FONT, 10), fill="#333333")
    _canvas.create_text(MARGIN, legend_y + 26, anchor="nw", fill="#444444",
                        font=(FONT, 10),
                        text="E:エンジニア  P:パイロット  出口:脱出口　"
                             "緑=通常  青=水没  濃紺=沈没")


# ---------- 他の担当者が呼ぶ関数 ----------
def show_map(island, players=None, treasures=None, exit_pos=None, message=None):
    """
    マップをウィンドウに描画する(描いたらすぐ戻る)。

    island    : island[行][列] が NORMAL / FLOODED / SUNK の 4x4 リスト
    players   : 辞書 {"engineer": [行,列], "pilot": [行,列]} (リストでも可)
    treasures : 未回収の財宝 {"fire": [[行,列],[行,列]], ...} (なくてもよい)
    exit_pos  : 脱出口の位置 [行,列]                         (なくてもよい)
    message   : 下に表示する文字(ターン数・残りアクションなど)(なくてもよい)
    """
    _ensure_window()
    try:
        _canvas.delete("all")

        for r in range(SIZE):
            for c in range(SIZE):
                _draw_cell(r, c, island[r][c])

        for name, r, c in _treasure_positions(treasures):
            _draw_treasure(r, c, name)

        if exit_pos is not None:
            _draw_exit(exit_pos[0], exit_pos[1])

        for name, (r, c) in _player_positions(players):
            _draw_player(r, c, name)

        _draw_info(message)
        _root.update()          # すぐ画面に反映して、処理を呼び出し元に返す
    except tk.TclError:
        # ウィンドウが閉じられていた場合は何もしない
        close_window()



# ---------- ターン開始時のテロップ ----------
def show_turn_overlay(message, on_close=None):
    global _overlay_callback

    _ensure_window()

    # テロップが消えた後の処理を保存
    _overlay_callback = on_close

    # テロップの背景を描く
    width = MARGIN * 2 + CELL * SIZE

    _canvas.create_rectangle(
        35, 140, width - 35, 370,
        fill="#15252d",
        outline="#ffffff",
        width=3,
        stipple="gray50",
        tags="turn_overlay"
    )

    # テロップの文字を描く
    _canvas.create_text(
        width // 2, 210,
        text=message,
        fill="#ffffff",
        font=(FONT, 18, "bold"),
        justify="center",
        tags="turn_overlay"
    )

    # Enterキーを押す案内
    _canvas.create_text(
        width // 2, 320,
        text="Enterキーを押してゲームを開始",
        fill="#ffffff",
        font=(FONT, 12),
        tags="turn_overlay"
    )

    # Enterキーを受け付ける
    _root.bind("<Return>", close_turn_overlay)


# ---------- テロップを消す関数 ----------
def close_turn_overlay(event=None):
    global _overlay_callback

    # テロップを消す
    if _canvas is not None:
        _canvas.delete("turn_overlay")

    # Enterキーの設定を解除
    if _root is not None:
        _root.unbind("<Return>")

    # テロップが消えた後の処理を実行
    if _overlay_callback is not None:
        callback = _overlay_callback
        _overlay_callback = None
        callback()

    return "break"


# ---------- 別名・互換用定義 ----------
create_map = create_island
draw_map = show_map

# map.py から間違えて create_players が import されても動くように対応
try:
    from player import create_players
except ImportError:
    pass


# ---------- 単体テスト(python map.py で実行すると動作確認できる) ----------
if __name__ == "__main__":
    from player import create_players
    from treasure import create_treasures

    # ゲームの初期設定
    island = create_island()
    players = create_players()
    exit_pos = [1, 2]
    treasures = create_treasures(exit_pos, players)

    # マップを表示
    draw_map(island, players, treasures, exit_pos)

    # ターン開始時のテロップを表示
    show_turn_overlay(
        "エンジニアのターン\n\n"
        "残りアクション：3\n"
        "回収した財宝：0 / 4"
    )

    keep_open()
