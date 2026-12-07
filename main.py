'''
# FORBIDDEN ISLAND
# ゲーム全体の進行を管理するプログラム
#
# 【ゲームの流れ】
# 1. マップ、プレイヤー、財宝を初期設定する
# 2. プレイヤーのターンを開始する
# 3. プレイヤーが3回行動する
#    ・移動
#    ・修復（エンジニアのみ、1ターンに最大2回）
#    ・財宝回収
# 4. 行動するたびに勝敗を確認する
# 5. ターン終了時に島を1マス水没させる
# 6. 水没後にもう一度勝敗を確認する
# 7. 次のプレイヤーに交代する
# 8. 勝利または敗北するまで2～7を繰り返す
#
# 【勝利条件】
# ・4個の財宝をすべて回収する
# ・2人とも脱出口に到着する
#
# 【敗北条件】
# ・脱出口が沈没する
# ・プレイヤーがいるマスが沈没する
# ・未回収の財宝があるマスが沈没する
'''

# 他のファイルからの読み込み
from map import create_map, show_map, keep_open, SIZE, SUNK
from player import create_players, move_engineer, move_pilot, start_turn
from flood import flood_island, repair_tile
from treasure import create_treasures, collect_treasure


'''ゲームの初期設定'''
island = create_map() # マップを作成
players = create_players() # プレイヤー情報を取得
exit_position = [1, 2] # 脱出口の位置を定義
treasures = create_treasures(exit_position, players) # 財宝の配置
turn = 0 # 現在のプレイヤーを管理（0:1人目 1:2人目）




'''ゲームの勝敗'''
# 勝敗を確認する関数
def check_game():

    exit_row = exit_position[0] # 脱出口の行・列番号
    exit_col = exit_position[1]

    '''敗北条件'''
    # 脱出口が沈んだら敗北
    if island[exit_row][exit_col] == SUNK: 
        return "lose"

    # プレイヤーが沈んだマスにいたら敗北
    for player in players: # 2人のプレイヤーを1人ずつ確認（for で繰り返し処理）
        row = player["position"][0] # プレイヤーの現在位置（行・列番号）を取得
        col = player["position"][1]

        if island[row][col] == SUNK: 
            return "lose"

    # 残っている財宝のマスが沈んだら敗北
    for treasure_name in treasures: # 2つの財宝を1つずつ確認（for で繰り返し処理）

        for position in treasures[treasure_name]:

            row = position[0] # 財宝の位置（行・列番号）を取得
            col = position[1]

            if island[row][col] == SUNK:
                return "lose"

    '''勝利条件'''
    # 財宝をすべて集め、2人とも脱出口に到着したら勝利
    if len(treasures) == 0: # 要素（未回収の財宝）の数（len）が0かどうか
        if players[0]["position"] == exit_position: # プレイヤーが二人とも脱出口にいるか
            if players[1]["position"] == exit_position:
                return "win"

    '''継続条件'''
    # 勝利条件にも敗北条件にも当てはまらなかったらゲームを継続
    return "continue" 



'''プレイヤー入力用'''
# 座標を入力する関数
def input_position():

    try: # try:エラーが発生する可能性がある処理を実行するときに使う
        row = int(input("行（1～4）："))
        col = int(input("列（1～4）："))
        return row, col

    except ValueError: # エラーの場合（ここでは数字以外を入力した場合）
        print("数字を入力してください")
        return None, None




'''ゲーム内容'''
# ゲーム開始
print("===== FORBIDDEN ISLAND =====")
print("財宝を4個集めて、2人で脱出しよう！")

# ゲームの繰り返し（ゲーム終了時はbreakで抜ける）
while True:

    player = players[turn] # プレイヤーを指定
    start_turn(player) # プレイヤーの行動に関する状態を初期化
    actions = 0 # 行動回数を初期化
    repairs = 0 # エンジニアの修復回数

    print("\n", player["name"], "のターンです")

    '''3アクション行う'''
    while actions < 3:

        # マップを表示
        show_map(island, players, treasures, exit_position) # 渡す情報は、島の情報・プレイヤーの位置・財宝の位置・脱出口の位置

        # アクション選択
        print("\n残りアクション：", 3 - actions)
        print("回収した財宝：", 4 - len(treasures), "/ 4")

        print("\n1：移動")
        print("2：修復")
        print("3：財宝回収")

        command = input("行動を選んでください：")

        success = False # 初期状態をFalseにしておき行動が成功したらTrueに変更する

        '''各コマンドの内容'''
        # 移動コマンドが選択された場合
        if command == "1": 
            if player["role"] == "engineer": 
                direction = input("移動方向（w:上 s:下 a:左 d:右）：")
                success = move_engineer(player, direction, island) # 移動に成功すればTrueに変更される
            else:
                print("移動先を入力してください")
                row, col = input_position()
                if row is not None and col is not None:
                    success = move_pilot(player, row, col, island)

        # 修復コマンドが選択された場合
        elif command == "2": 

            if player["role"] == "engineer":
                if repairs < 2:
                    print("修復するマスを入力してください")
                    row, col = input_position()
                    if row is not None and col is not None:
                        if 0 <= row < SIZE and 0 <= col < SIZE:
                            success = repair_tile(player, row, col, island)
                            if success:
                                repairs = repairs + 1
                        else:
                            print("マップの範囲外です")
                else:
                    print("このターンの修復回数は上限です")
            else:
                if repairs == 1:
                    print("パイロットは１ターンにつき１回しか修復できません")

        # 財宝回収コマンドが選択された場合
        elif command == "3":
            success = collect_treasure(player, treasures)

        else:
            print("正しい番号を入力してください")

        # 成功した行動だけ回数を消費
        if success:
            actions = actions + 1
            # 移動以外の行動（修復・回収）でもプレイヤーのアクション数を同期
            if command != "1":
                player["actions"] = player["actions"] - 1

        # 勝敗を確認
        result = check_game()

        if result == "win":
            show_map(island, players, treasures, exit_position)
            print("おめでとう！ゲームクリア！")
            break

        elif result == "lose":
            show_map(island, players, treasures, exit_position)
            print("ゲームオーバー！")
            break

    # ゲームが終了していたらループを抜ける
    if result == "win" or result == "lose":
        break

    # ターン終了時に島を水没させる
    print("\n島の水没処理を行います")

    flood_island(island)

    # 水没後に勝敗を確認
    result = check_game()

    if result == "win":
        show_map(island, players, treasures, exit_position)
        print("おめでとう！ゲームクリア！")
        break

    elif result == "lose":
        show_map(island, players, treasures, exit_position)
        print("ゲームオーバー！")
        break

    # 次のプレイヤーへ交代
    turn = (turn + 1) % 2


print("\nゲームを終了します（Ctr+Cで終了）")
keep_open()
