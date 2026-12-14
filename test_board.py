
import numpy as np

from board import ConnectFourGame
from config import ROWS, COLS, EMPTY, HUMAN, AI


def check_test(name, condition):
    result = bool(condition)

    print(
        name + ":",
        "DAT" if result else "KHONG DAT"
    )

    return result


results = []

game = ConnectFourGame()


# ==========================================
# T01 - BAN CO BAN DAU
# ==========================================

result = (
    isinstance(game.board, np.ndarray)
    and game.board.shape == (6, 7)
    and len(game.get_valid_moves()) == 7
    and np.all(game.board == EMPTY)
)

results.append(check_test("T01 - Ban co ban dau", result))


# ==========================================
# T02 - THA QUAN VAO COT TRONG
# ==========================================

game.reset()

row = game.drop_piece(3, HUMAN)

result = (
    row == ROWS - 1
    and game.board[ROWS - 1, 3] == HUMAN
)

results.append(check_test("T02 - Tha quan vao cot trong", result))


# ==========================================
# T03 - KIEM TRA COT DAY
# ==========================================

game.reset()

for _ in range(ROWS):
    game.drop_piece(0, HUMAN)

result = (
    not game.is_valid_move(0)
    and game.drop_piece(0, AI) is None
)

results.append(check_test("T03 - Cot day", result))


# ==========================================
# T04 - CHIEN THANG NGANG
# ==========================================

game.reset()

game.board[5, 0:4] = HUMAN

result = game.check_winner(HUMAN)

results.append(check_test("T04 - Thang ngang", result))


# ==========================================
# T05 - CHIEN THANG DOC
# ==========================================

game.reset()

game.board[2:6, 0] = HUMAN

result = game.check_winner(HUMAN)

results.append(check_test("T05 - Thang doc", result))


# ==========================================
# T06 - CHIEN THANG CHEO LEN
# ==========================================

game.reset()

for i in range(4):
    game.board[5 - i, i] = HUMAN

result = game.check_winner(HUMAN)

results.append(check_test("T06 - Thang cheo len", result))


# ==========================================
# T07 - CHIEN THANG CHEO XUONG
# ==========================================

game.reset()

for i in range(4):
    game.board[2 + i, i] = HUMAN

result = game.check_winner(HUMAN)

results.append(check_test("T07 - Thang cheo xuong", result))


# ==========================================
# T08 - CHUA DU DIEU KIEN THANG
# ==========================================

game.reset()

game.board[5, 0:3] = HUMAN

result = (
    not game.check_winner(HUMAN)
    and not game.check_winner(AI)
)

results.append(check_test("T08 - Trang thai chua ket thuc", result))


# ==========================================
# T09 - BAN CO DAY NHUNG KHONG CO NGUOI THANG
# ==========================================

game.reset()

pattern = [
    HUMAN, HUMAN, HUMAN, AI, AI, AI, HUMAN
]

reverse_pattern = [
    AI if piece == HUMAN else HUMAN
    for piece in pattern
]

for row in range(ROWS):
    if row % 2 == 0:
        game.board[row, :] = pattern
    else:
        game.board[row, :] = reverse_pattern

result = (
    game.board_full()
    and not game.check_winner(HUMAN)
    and not game.check_winner(AI)
)

results.append(check_test("T09 - Ban co hoa", result))


# ==========================================
# TONG KET
# ==========================================

passed = sum(results)
total = len(results)

print("\n========== TONG KET ==========")
print(f"So bai kiem thu: {total}")
print(f"So bai dat: {passed}")
print(f"So bai khong dat: {total - passed}")

if passed == total:
    print("TAT CA KIEM THU LUAT CHOI THANH CONG!")
else:
    raise SystemExit("CON BAI KIEM THU CHUA DAT!")
