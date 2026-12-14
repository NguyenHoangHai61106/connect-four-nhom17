import numpy as np
from config import (
    ROWS,
    COLS,
    EMPTY,
    HUMAN,
    AI
)


class ConnectFourGame:

    # Khởi tạo trò chơi
    def __init__(self):
        self.reset()

    # Đặt lại bàn cờ
    def reset(self):
    # Khởi tạo ma trận NumPy kích thước 6 x 7
        self.board = np.zeros((ROWS, COLS), dtype=int)

        self.current_player = HUMAN
        self.game_over = False
        self.winner = EMPTY

    # Kiểm tra nước đi hợp lệ
    def is_valid_move(self, col, board=None):
        board = self.board if board is None else board

        return (
            0 <= col < COLS
            and board[0][col] == EMPTY
        )

    # Lấy danh sách cột hợp lệ
    def get_valid_moves(self, board=None):
        board = self.board if board is None else board

        return [
            col for col in range(COLS)
            if board[0][col] == EMPTY
        ]

    # Tìm hàng trống tiếp theo
    def get_next_open_row(self, col, board=None):
        board = self.board if board is None else board

        for row in range(ROWS - 1, -1, -1):
            if board[row][col] == EMPTY:
                return row

        return None

    # Thả quân vào bàn cờ
    def drop_piece(self, col, piece, board=None):
        board = self.board if board is None else board

        if not self.is_valid_move(col, board):
            return None

        row = self.get_next_open_row(col, board)

        if row is None:
            return None

        board[row][col] = piece

        return row

    # Kiểm tra bàn cờ đã đầy chưa
    def board_full(self, board=None):
        board = self.board if board is None else board

        return all(
            board[0][col] != EMPTY
            for col in range(COLS)
        )

    # Tìm vị trí 4 quân thắng
    def get_winning_line(self, piece, board=None):
        board = self.board if board is None else board

        # Kiểm tra ngang
        for row in range(ROWS):
            for col in range(COLS - 3):
                if all(
                    board[row][col + offset] == piece
                    for offset in range(4)
                ):
                    return [
                        (row, col + offset)
                        for offset in range(4)
                    ]

        # Kiểm tra dọc
        for row in range(ROWS - 3):
            for col in range(COLS):
                if all(
                    board[row + offset][col] == piece
                    for offset in range(4)
                ):
                    return [
                        (row + offset, col)
                        for offset in range(4)
                    ]

        # Kiểm tra chéo lên
        for row in range(ROWS - 3):
            for col in range(COLS - 3):
                if all(
                    board[row + offset][col + offset] == piece
                    for offset in range(4)
                ):
                    return [
                        (row + offset, col + offset)
                        for offset in range(4)
                    ]

        # Kiểm tra chéo xuống
        for row in range(3, ROWS):
            for col in range(COLS - 3):
                if all(
                    board[row - offset][col + offset] == piece
                    for offset in range(4)
                ):
                    return [
                        (row - offset, col + offset)
                        for offset in range(4)
                    ]

        return []

    # Kiểm tra chiến thắng
    def check_winner(self, piece, board=None):
        return bool(self.get_winning_line(piece, board))

    # Lấy tất cả cửa sổ 4 ô liên tiếp
    def iter_windows(self, board):
        windows = []

        # Ngang
        for row in range(ROWS):
            for col in range(COLS - 3):
                windows.append([
                    board[row][col + offset]
                    for offset in range(4)
                ])

        # Dọc
        for row in range(ROWS - 3):
            for col in range(COLS):
                windows.append([
                    board[row + offset][col]
                    for offset in range(4)
                ])

        # Chéo lên
        for row in range(ROWS - 3):
            for col in range(COLS - 3):
                windows.append([
                    board[row + offset][col + offset]
                    for offset in range(4)
                ])

        # Chéo xuống
        for row in range(3, ROWS):
            for col in range(COLS - 3):
                windows.append([
                    board[row - offset][col + offset]
                    for offset in range(4)
                ])

        return windows

    # Đánh giá một cửa sổ 4 ô
    def evaluate_window(self, window, weights):
        score = 0

        ai_count = window.count(AI)
        human_count = window.count(HUMAN)
        empty_count = window.count(EMPTY)

        if ai_count == 4:
            score += weights["four"]

        elif ai_count == 3 and empty_count == 1:
            score += weights["three"]

        elif ai_count == 2 and empty_count == 2:
            score += weights["two"]

        if human_count == 4:
            score -= weights["four"]

        elif human_count == 3 and empty_count == 1:
            score -= weights["block_three"]

        elif human_count == 2 and empty_count == 2:
            score -= weights["block_two"]

        return score

    # Đánh giá toàn bộ bàn cờ
    
    # Đánh giá toàn bộ bàn cờ theo Bảng 2.1
    def score_position(self, board, weights):

        # AI chiến thắng
        if self.check_winner(AI, board):
            return 1_000_000

        # Người chơi chiến thắng
        if self.check_winner(HUMAN, board):
            return -1_000_000

        score = 0

        # Ưu tiên kiểm soát cột giữa
        center_col = COLS // 2

        for row in range(ROWS):
            if board[row][center_col] == AI:
                score += weights["center"]

        # Đánh giá toàn bộ 69 cửa sổ 4 ô
        for window in self.iter_windows(board):
            score += self.evaluate_window(window, weights)

        return score

