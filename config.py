
from dataclasses import dataclass

# ==============================
# 1. CẤU HÌNH BÀN CỜ
# ==============================

ROWS = 6
COLS = 7

EMPTY = 0
HUMAN = 1
AI = 2


# ==============================
# 2. CẤU HÌNH GIAO DIỆN
# ==============================

CELL_SIZE = 92
TOP_SPACE = 122
BOARD_MARGIN = 24
PANEL_WIDTH = 320

WINDOW_WIDTH = COLS * CELL_SIZE + PANEL_WIDTH + BOARD_MARGIN * 3
WINDOW_HEIGHT = TOP_SPACE + ROWS * CELL_SIZE + BOARD_MARGIN

FPS = 60


# ==============================
# 3. MÀU SẮC
# ==============================

APP_BG = (12, 18, 28)

BOARD_COLOR = (58, 75, 104)
BOARD_FRAME = (44, 57, 80)
BOARD_GLOW = (94, 118, 160)

PANEL_BG = (18, 27, 40)
PANEL_CARD_BG = (24, 35, 50)

TEXT_COLOR = (240, 244, 248)
MUTED_TEXT = (145, 157, 174)

HUMAN_COLOR = (230, 78, 78)
AI_COLOR = (234, 191, 54)

EMPTY_COLOR = (216, 223, 236)
SLOT_COLOR = (18, 27, 42)
SLOT_RING = (74, 92, 124)

BUTTON_BG = (26, 37, 54)
BUTTON_HOVER = (35, 50, 73)
BUTTON_ACTIVE = (78, 130, 214)

STATUS_WIN = (44, 139, 88)
STATUS_DRAW = (92, 106, 124)

OUTLINE_COLOR = (42, 56, 79)
SHADOW_COLOR = (5, 9, 16)


# ==============================
# 4. TRỌNG SỐ VỊ TRÍ
# ==============================

POSITION_WEIGHTS = [
    [3, 4, 5, 7, 5, 4, 3],
    [4, 6, 8, 10, 8, 6, 4],
    [5, 8, 11, 13, 11, 8, 5],
    [5, 8, 11, 13, 11, 8, 5],
    [4, 6, 8, 10, 8, 6, 4],
    [3, 4, 5, 7, 5, 4, 3],
]


# ==============================
# 5. CẤU HÌNH ĐỘ KHÓ
# ==============================

@dataclass(frozen=True)
class DifficultyProfile:
    name: str
    depth: int
    weights: dict[str, int]
    random_move_chance: float = 0.0



DIFFICULTY_PROFILES = {
    "Easy": DifficultyProfile(
        name="Easy",
        depth=3,
        weights={
            "four": 1_000_000,
            "three": 10,
            "two": 4,
            "block_three": 80,
            "block_two": 3,
            "center": 3,
            "position": 0,
        },
        random_move_chance=0.0,
    ),

    "Medium": DifficultyProfile(
        name="Medium",
        depth=4,
        weights={
            "four": 1_000_000,
            "three": 10,
            "two": 4,
            "block_three": 80,
            "block_two": 3,
            "center": 3,
            "position": 0,
        },
        random_move_chance=0.0,
    ),

    "Hard": DifficultyProfile(
        name="Hard",
        depth=5,
        weights={
            "four": 1_000_000,
            "three": 10,
            "two": 4,
            "block_three": 80,
            "block_two": 3,
            "center": 3,
            "position": 0,
        },
        random_move_chance=0.0,
    ),
}

