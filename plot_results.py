
import csv
from pathlib import Path

import matplotlib.pyplot as plt


# ==========================================
# 1. ĐỌC DỮ LIỆU BENCHMARK
# ==========================================

csv_path = Path("results/benchmark_repeated.csv")

output_dir = Path("results")
output_dir.mkdir(exist_ok=True)

if not csv_path.exists():
    raise FileNotFoundError(
        f"Khong tim thay file: {csv_path}"
    )

with open(csv_path, "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    data = list(reader)

if not data:
    raise ValueError("File benchmark khong co du lieu.")

depths = [int(row["depth"]) for row in data]

minimax_nodes = [
    int(row["minimax_nodes"]) for row in data
]

alpha_beta_nodes = [
    int(row["alpha_beta_nodes"]) for row in data
]

minimax_times = [
    float(row["minimax_time"]) for row in data
]

alpha_beta_times = [
    float(row["alpha_beta_time"]) for row in data
]

# Kiểm tra tính nhất quán của điểm đánh giá
if not all(row["same_score"] == "True" for row in data):
    raise ValueError(
        "Phat hien ket qua danh gia khong dong nhat!"
    )


# ==========================================
# 2. HÌNH 4.1 - SO SÁNH SỐ NÚT DUYỆT
# ==========================================

plt.figure(figsize=(10, 6))

plt.plot(
    depths,
    minimax_nodes,
    marker="o",
    linewidth=2,
    label="Minimax"
)

plt.plot(
    depths,
    alpha_beta_nodes,
    marker="s",
    linewidth=2,
    label="Minimax + Alpha-Beta"
)

plt.yscale("log")

plt.xlabel("Do sau tim kiem")
plt.ylabel("So nut duoc duyet (log)")
plt.title("So sanh so nut duyet cua hai thuat toan")

plt.xticks(depths)
plt.grid(True, alpha=0.3)
plt.legend()

plt.tight_layout()

plt.savefig(
    output_dir / "Hinh_4_1_So_nut_duyet.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# ==========================================
# 3. HÌNH 4.2 - SO SÁNH THỜI GIAN XỬ LÝ
# ==========================================

plt.figure(figsize=(10, 6))

plt.plot(
    depths,
    minimax_times,
    marker="o",
    linewidth=2,
    label="Minimax"
)

plt.plot(
    depths,
    alpha_beta_times,
    marker="s",
    linewidth=2,
    label="Minimax + Alpha-Beta"
)

plt.yscale("log")

plt.xlabel("Do sau tim kiem")
plt.ylabel("Thoi gian xu ly (giay, log)")
plt.title("So sanh thoi gian xu ly cua hai thuat toan")

plt.xticks(depths)
plt.grid(True, alpha=0.3)
plt.legend()

plt.tight_layout()

plt.savefig(
    output_dir / "Hinh_4_2_Thoi_gian_xu_ly.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# ==========================================
# 4. THÔNG BÁO KẾT QUẢ
# ==========================================

print("\nDA TAO THANH CONG HAI BIEU DO!")

print("Hinh 4.1:", output_dir / "Hinh_4_1_So_nut_duyet.png")
print("Hinh 4.2:", output_dir / "Hinh_4_2_Thoi_gian_xu_ly.png")
