
import random

from board import ConnectFourGame
from ai import ConnectFourAI
from config import HUMAN, AI, DIFFICULTY_PROFILES


def simulate_game(ai, game, profile, rng):

    game.reset()
    current_player = HUMAN

    while True:

        valid_moves = game.get_valid_moves()

        if not valid_moves:
            return "DRAW"

        # Đối thủ ngẫu nhiên
        if current_player == HUMAN:
            col = rng.choice(valid_moves)

        # AI sử dụng Minimax + Alpha-Beta
        else:
            col, report = ai.choose_move(
                game.board, profile
            )

            if col is None:
                return "DRAW"

        row = game.drop_piece(col, current_player)

        if row is None:
            raise RuntimeError("Nuoc di khong hop le!")

        if game.check_winner(current_player):
            return "AI_WIN" if current_player == AI else "HUMAN_WIN"

        if game.board_full():
            return "DRAW"

        current_player = AI if current_player == HUMAN else HUMAN


def main():

    game = ConnectFourGame()
    ai = ConnectFourAI(game)

    # Độ sâu 4 theo báo cáo
    profile = DIFFICULTY_PROFILES["Medium"]

    # Tạo đối thủ ngẫu nhiên có thể tái lập
    rng = random.Random(2026)

    wins = 0
    losses = 0
    draws = 0

    total_games = 10

    print("\nAI DAU VOI DOI THU NGAU NHIEN")
    print("Do sau:", profile.depth)
    print("-" * 45)

    for i in range(1, total_games + 1):

        result = simulate_game(ai, game, profile, rng)

        if result == "AI_WIN":
            wins += 1
        elif result == "HUMAN_WIN":
            losses += 1
        else:
            draws += 1

        print(f"Van {i}: {result}")

    print("\n========== TONG KET ==========")
    print("Tong so van:", total_games)
    print("AI thang:", wins)
    print("AI thua:", losses)
    print("Hoa:", draws)

    print("Ty le thang:", round(wins / total_games * 100, 2), "%")


if __name__ == "__main__":
    main()
