import numpy as np
from copy import deepcopy

from board import ConnectFourGame
from ai import ConnectFourAI
from config import HUMAN, AI, DIFFICULTY_PROFILES


def run_test(name, moves, expected_col):
    game = ConnectFourGame()

    # Tạo bàn cờ kiểm thử
    for col, piece in moves:
        row = game.drop_piece(col, piece)

        if row is None:
            raise RuntimeError("Nuoc di kiem thu khong hop le")

        if game.check_winner(piece):
            raise RuntimeError("Ban co da ket thuc truoc khi kiem thu")

    original_board = deepcopy(game.board)

    ai = ConnectFourAI(game)
    profile = DIFFICULTY_PROFILES["Hard"]

    # Kiểm tra Minimax thuần
    plain_board = deepcopy(original_board)

    plain_col, plain_report = ai.choose_move_plain(
        plain_board, profile
    )

    # Kiểm tra Alpha-Beta
    ab_board = deepcopy(original_board)

    ab_col, ab_report = ai.choose_move(
        ab_board, profile
    )

    print("\n==========", name, "==========")

    print("Minimax thuần chọn cột:", plain_col)
    print("Alpha-Beta chọn cột:", ab_col)

    print("Minimax thuần đúng:", plain_col == expected_col)
    print("Alpha-Beta đúng:", ab_col == expected_col)

    print("Điểm Minimax:", plain_report.best_score)
    print("Điểm Alpha-Beta:", ab_report.best_score)

    print("Bàn cờ không thay đổi:",
          np.array_equal(plain_board, original_board)
and np.array_equal(ab_board, original_board))

    return (
    plain_col == expected_col
    and ab_col == expected_col
    and np.array_equal(plain_board, original_board)
    and np.array_equal(ab_board, original_board)
    )   


# Tình huống A: AI có cơ hội thắng ngay
winning_moves = [
    (6, HUMAN),
    (0, AI),
    (6, HUMAN),
    (1, AI),
    (5, HUMAN),
    (2, AI),
    (4, HUMAN),
]

# Tình huống B: AI phải chặn đối thủ
blocking_moves = [
    (0, HUMAN),
    (6, AI),
    (1, HUMAN),
    (6, AI),
    (2, HUMAN),
    (5, AI),
    (0, HUMAN),
]


win_ok = run_test(
    "AI TIM NUOC THANG",
    winning_moves,
    3
)

block_ok = run_test(
    "AI CHAN DOI THU",
    blocking_moves,
    3
)

print("\n========== TONG KET ==========")
print("AI tim nuoc thang:", "DAT" if win_ok else "KHONG DAT")
print("AI chan doi thu:", "DAT" if block_ok else "KHONG DAT")

if win_ok and block_ok:
    print("TAT CA KIEM THU THANH CONG!")
