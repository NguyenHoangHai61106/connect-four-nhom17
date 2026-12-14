import numpy as np
import csv
import statistics
from copy import deepcopy
from dataclasses import replace
from pathlib import Path

from board import ConnectFourGame
from ai import ConnectFourAI
from config import DIFFICULTY_PROFILES


REPEATS = 3


def run_benchmark():

    game = ConnectFourGame()
    ai = ConnectFourAI(game)

    base_profile = DIFFICULTY_PROFILES["Hard"]

    results = []

    output_dir = Path("results")
    output_dir.mkdir(exist_ok=True)

    print("\nBENCHMARK MINIMAX VS ALPHA-BETA")
    print("So lan lap:", REPEATS)
    print("-" * 105)

    for depth in range(1, 7):

        profile = replace(
            base_profile,
            depth=depth,
            random_move_chance=0.0
        )

        minimax_times = []
        alphabeta_times = []

        minimax_nodes = []
        alphabeta_nodes = []

        alphabeta_prunes = []

        scores_match = True

        for _ in range(REPEATS):

            # Bàn cờ cho Minimax
            board1 = deepcopy(game.board)

            move1, report1 = ai.choose_move_plain(
                board1, profile
            )

            # Bàn cờ cho Alpha-Beta
            board2 = deepcopy(game.board)

            move2, report2 = ai.choose_move(
                board2, profile
            )

            if report1.best_score != report2.best_score:
                scores_match = False

            minimax_times.append(report1.elapsed)
            alphabeta_times.append(report2.elapsed)

            minimax_nodes.append(report1.nodes)
            alphabeta_nodes.append(report2.nodes)

            alphabeta_prunes.append(report2.prunes)

            if (not np.array_equal(board1, game.board)or not np.array_equal(board2, game.board)):
                raise RuntimeError("Ban co bi thay doi sau tim kiem!")

        # Lấy trung vị thời gian
        time_minimax = statistics.median(minimax_times)
        time_alpha_beta = statistics.median(alphabeta_times)

        # Số nút và số lần cắt tỉa
        nodes_minimax = int(statistics.median(minimax_nodes))
        nodes_alpha_beta = int(statistics.median(alphabeta_nodes))

        prunes = int(statistics.median(alphabeta_prunes))

        # Tính tỷ lệ giảm số nút
        reduction = (
            (nodes_minimax - nodes_alpha_beta)
            / nodes_minimax
        ) * 100

        # Tính tốc độ tương đối
        speedup = (
            time_minimax / time_alpha_beta
            if time_alpha_beta > 0
            else 0
        )

        print(f"\nDo sau: {depth}")
        print("Minimax - So nut:", nodes_minimax)
        print("Alpha-Beta - So nut:", nodes_alpha_beta)
        print("So lan cat tia:", prunes)
        print("Giam so nut:", round(reduction, 2), "%")
        print("TG Minimax:", round(time_minimax, 6), "giay")
        print("TG Alpha-Beta:", round(time_alpha_beta, 6), "giay")
        print("Cung diem:", scores_match)

        results.append({
            "depth": depth,
            "repeats": REPEATS,
            "minimax_nodes": nodes_minimax,
            "alpha_beta_nodes": nodes_alpha_beta,
            "alpha_beta_prunes": prunes,
            "reduction_percent": round(reduction, 2),
            "minimax_time": round(time_minimax, 6),
            "alpha_beta_time": round(time_alpha_beta, 6),
            "speedup": round(speedup, 2),
            "same_score": scores_match
        })

    # Lưu kết quả, không ghi đè benchmark lần đầu
    csv_path = output_dir / "benchmark_repeated.csv"

    with open(
        csv_path,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)

    print("\n" + "-" * 105)
    print("HOAN THANH BENCHMARK!")
    print("Ket qua:", csv_path)


if __name__ == "__main__":
    run_benchmark()
