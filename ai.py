
import math
import random
import time

from dataclasses import dataclass, field

from config import AI, HUMAN, EMPTY, COLS, DifficultyProfile
from board import ConnectFourGame


# ==========================================
# 1. THỐNG KÊ QUÁ TRÌNH TÌM KIẾM
# ==========================================

@dataclass
class SearchStats:
    nodes: int = 0
    prunes: int = 0


# ==========================================
# 2. BÁO CÁO KẾT QUẢ PHÂN TÍCH AI
# ==========================================

@dataclass
class AIReport:
    elapsed: float
    nodes: int
    prunes: int
    best_score: int
    top_moves: list[tuple[int, int]] = field(default_factory=list)


# ==========================================
# 3. LỚP CONNECT FOUR AI
# ==========================================

class ConnectFourAI:

    def __init__(self, game: ConnectFourGame) -> None:
        self.game = game

    # --------------------------------------
    # Sắp xếp thứ tự nước đi
    # --------------------------------------

    def order_moves(
        self,
        board: list[list[int]],
        valid_moves: list[int],
        piece: int,
        weights: dict[str, int],
    ) -> list[int]:

        ranked_moves = []

        for col in valid_moves:

            row = self.game.get_next_open_row(col, board)

            if row is None:
                continue

            # Thử đặt quân
            board[row][col] = piece

            # Đánh giá bàn cờ
            score = self.game.score_position(board, weights)

            # Hoàn tác nước đi thử
            board[row][col] = EMPTY

            if piece == HUMAN:
                score = -score

            center_bias = -abs((COLS // 2) - col)

            ranked_moves.append((score, center_bias, col))

        ranked_moves.sort(reverse=True)

        return [col for _, _, col in ranked_moves]

    # --------------------------------------
    # Thuật toán Minimax kết hợp Alpha-Beta
    # --------------------------------------

    def minimax(
        self,
        board: list[list[int]],
        depth: int,
        alpha: float,
        beta: float,
        maximizing_player: bool,
        weights: dict[str, int],
        stats: SearchStats,
    ) -> tuple[int | None, int]:

        stats.nodes += 1

        valid_moves = self.game.get_valid_moves(board)

        ai_wins = self.game.check_winner(AI, board)
        human_wins = self.game.check_winner(HUMAN, board)

        # Điều kiện dừng
        if depth == 0 or ai_wins or human_wins or not valid_moves:

            if ai_wins:
                return None, 1_000_000 + depth

            if human_wins:
                return None, -1_000_000 - depth

            if not valid_moves:
                return None, 0

            return None, self.game.score_position(board, weights)

        # ==================================
        # Lượt MAX: AI
        # ==================================

        if maximizing_player:

            best_score = -math.inf
            best_col = valid_moves[0]

            for col in self.order_moves(
                board, valid_moves, AI, weights
            ):

                row = self.game.get_next_open_row(col, board)

                if row is None:
                    continue

                board[row][col] = AI

                _, score = self.minimax(
                    board,
                    depth - 1,
                    alpha,
                    beta,
                    False,
                    weights,
                    stats
                )

                board[row][col] = EMPTY

                if score > best_score:
                    best_score = score
                    best_col = col

                alpha = max(alpha, best_score)

                # Điều kiện cắt tỉa
                if alpha >= beta:
                    stats.prunes += 1
                    break

            return best_col, int(best_score)

        # ==================================
        # Lượt MIN: Người chơi
        # ==================================

        best_score = math.inf
        best_col = valid_moves[0]

        for col in self.order_moves(
            board, valid_moves, HUMAN, weights
        ):

            row = self.game.get_next_open_row(col, board)

            if row is None:
                continue

            board[row][col] = HUMAN

            _, score = self.minimax(
                board,
                depth - 1,
                alpha,
                beta,
                True,
                weights,
                stats
            )

            board[row][col] = EMPTY

            if score < best_score:
                best_score = score
                best_col = col

            beta = min(beta, best_score)

            # Điều kiện cắt tỉa
            if alpha >= beta:
                stats.prunes += 1
                break

        return best_col, int(best_score)
    
    # ==========================================
    # MINIMAX THUẦN - KHÔNG CẮT TỈA ALPHA-BETA
    # ==========================================

    def minimax_plain(
        self,
        board: list[list[int]],
        depth: int,
        maximizing_player: bool,
        weights: dict[str, int],
        stats: SearchStats,
    ) -> tuple[int | None, int]:

        # Đếm số nút được duyệt
        stats.nodes += 1

        valid_moves = self.game.get_valid_moves(board)

        ai_wins = self.game.check_winner(AI, board)
        human_wins = self.game.check_winner(HUMAN, board)

        # Điều kiện dừng
        if depth == 0 or ai_wins or human_wins or not valid_moves:

            if ai_wins:
                return None, 1_000_000 + depth

            if human_wins:
                return None, -1_000_000 - depth

            if not valid_moves:
                return None, 0

            return None, self.game.score_position(board, weights)

        # ==================================
        # MAX: AI tìm điểm cao nhất
        # ==================================

        if maximizing_player:

            best_score = -math.inf
            best_col = valid_moves[0]

            for col in self.order_moves(
                board, valid_moves, AI, weights
            ):

                row = self.game.get_next_open_row(col, board)

                if row is None:
                    continue

                board[row][col] = AI

                _, score = self.minimax_plain(
                    board,
                    depth - 1,
                    False,
                    weights,
                    stats
                )

                # Hoàn tác nước đi
                board[row][col] = EMPTY

                if score > best_score:
                    best_score = score
                    best_col = col

            return best_col, int(best_score)

        # ==================================
        # MIN: Người chơi tìm điểm thấp nhất
        # ==================================

        best_score = math.inf
        best_col = valid_moves[0]

        for col in self.order_moves(
            board, valid_moves, HUMAN, weights
        ):

            row = self.game.get_next_open_row(col, board)

            if row is None:
                continue

            board[row][col] = HUMAN

            _, score = self.minimax_plain(
                board,
                depth - 1,
                True,
                weights,
                stats
            )

            # Hoàn tác nước đi
            board[row][col] = EMPTY

            if score < best_score:
                best_score = score
                best_col = col

        return best_col, int(best_score)


    # --------------------------------------
    # Chọn nước đi tốt nhất cho AI
    # --------------------------------------

    # ==========================================
    # CHỌN NƯỚC ĐI BẰNG MINIMAX THUẦN
    # ==========================================

    def choose_move_plain(
        self,
        board: list[list[int]],
        profile: DifficultyProfile
    ) -> tuple[int | None, AIReport]:

        valid_moves = self.game.get_valid_moves(board)

        if not valid_moves:
            return None, AIReport(0.0, 0, 0, 0, [])

        # Khởi tạo thống kê
        stats = SearchStats(nodes=1)

        start = time.perf_counter()

        best_score = -math.inf
        best_col = valid_moves[0]

        root_scores = []

        # Duyệt các nước đi tại nút gốc
        for col in self.order_moves(
            board, valid_moves, AI, profile.weights
        ):

            row = self.game.get_next_open_row(col, board)

            if row is None:
                continue

            board[row][col] = AI

            # Gọi Minimax thuần, không có Alpha và Beta
            _, score = self.minimax_plain(
                board,
                profile.depth - 1,
                False,
                profile.weights,
                stats
            )

            # Hoàn tác nước đi thử
            board[row][col] = EMPTY

            root_scores.append((col, int(score)))

            if score > best_score:
                best_score = score
                best_col = col

        elapsed = time.perf_counter() - start

        top_moves = sorted(
            root_scores,
            key=lambda item: item[1],
            reverse=True
        )[:3]

        # Tạo báo cáo kết quả
        report = AIReport(
            elapsed=elapsed,
            nodes=stats.nodes,
            prunes=stats.prunes,
            best_score=int(best_score),
            top_moves=top_moves
        )

        return best_col, report


    def choose_move(
        self,
        board: list[list[int]],
        profile: DifficultyProfile
    ) -> tuple[int | None, AIReport]:

        valid_moves = self.game.get_valid_moves(board)

        if not valid_moves:
            return None, AIReport(0.0, 0, 0, 0, [])

        # Kiểm tra khả năng chọn ngẫu nhiên
        if (
            profile.random_move_chance
            and random.random() < profile.random_move_chance
        ):

            chosen_col = random.choice(valid_moves)

            row = self.game.get_next_open_row(chosen_col, board)

            best_score = 0

            if row is not None:

                board[row][chosen_col] = AI

                best_score = self.game.score_position(
                    board, profile.weights
                )

                board[row][chosen_col] = EMPTY

            report = AIReport(
                elapsed=0.0,
                nodes=0,
                prunes=0,
                best_score=int(best_score),
                top_moves=[(chosen_col, int(best_score))]
            )

            return chosen_col, report

        # Khởi tạo thống kê
        stats = SearchStats(nodes=1)

        start = time.perf_counter()

        best_score = -math.inf
        best_col = valid_moves[0]

        root_scores = []
        # Khởi tạo Alpha tại nút gốc
        alpha = -math.inf

        # Duyệt các nước đi tại nút gốc
        for col in self.order_moves(
            board, valid_moves, AI, profile.weights
        ):

            row = self.game.get_next_open_row(col, board)

            if row is None:
                continue

            board[row][col] = AI

            __, score = self.minimax(
                board,
                profile.depth - 1,
                alpha,
                math.inf,
                False,
                profile.weights,
                stats,
            )

            board[row][col] = EMPTY

            root_scores.append((col, int(score)))

            if score > best_score:
                best_score = score
                best_col = col
            # Cập nhật cận Alpha cho các nhánh tiếp theo
            alpha = max(alpha, best_score)

        elapsed = time.perf_counter() - start

        top_moves = sorted(
            root_scores,
            key=lambda item: item[1],
            reverse=True
        )[:3]

        # Tạo báo cáo AI
        report = AIReport(
            elapsed=elapsed,
            nodes=stats.nodes,
            prunes=stats.prunes,
            best_score=int(best_score),
            top_moves=top_moves
        )

        return best_col, report
