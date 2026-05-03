import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
PUZZLE_SIZE = 3
PUZZLE_AREA_WIDTH = 600
PUZZLE_AREA_HEIGHT = 400
PIECE_SIZE = 150
GRID_SIZE = 150

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
LIGHT_BLUE = (173, 216, 230)
DARK_BLUE = (0, 0, 139)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
DREAM_COLOR = (180, 100, 255)

LEVELS = [
    {"name": "月光森林", "difficulty": "简单", "grid": 2, "image": "assets/images/level1.jpg"},
    {"name": "星空梦境", "difficulty": "普通", "grid": 3, "image": "assets/images/level2.jpg"},
    {"name": "幻彩花园", "difficulty": "困难", "grid": 4, "image": "assets/images/level3.jpg"},
    {"name": "云端城堡", "difficulty": "专家", "grid": 5, "image": "assets/images/level4.jpg"}
]

BUTTON_FONT_SIZE = 36
TITLE_FONT_SIZE = 48
HINT_FONT_SIZE = 24
