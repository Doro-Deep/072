import pygame
import os
import sys

def get_chinese_font(size):
    font_paths = [
        "C:/Windows/Fonts/msyh.ttc",
        "C:/Windows/Fonts/simhei.ttf",
        "C:/Windows/Fonts/simsun.ttc",
        "C:/Windows/Fonts/msyhbd.ttc",
        "/System/Library/Fonts/PingFang.ttc",
        "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf",
        "/usr/share/fonts/TTF/wqy-microhei.ttc",
    ]
    
    font_names = [
        "microsoftyaheimicrosoftyaheiui",
        "microsoftyahei",
        "simhei",
        "simsun",
        "nsimsun",
        "mingliu",
        "pmingliu",
    ]
    
    for font_path in font_paths:
        if os.path.exists(font_path):
            try:
                return pygame.font.Font(font_path, size)
            except:
                continue
    
    for font_name in font_names:
        try:
            return pygame.font.SysFont(font_name, size)
        except:
            continue
    
    try:
        default_font = pygame.font.Font(None, size)
        test_text = default_font.render("测试", True, (255, 255, 255))
        return default_font
    except:
        pass
    
    return pygame.font.Font(None, size)

class FontManager:
    _instance = None
    _fonts = {}
    
    @classmethod
    def get_font(cls, size):
        if size not in cls._fonts:
            cls._fonts[size] = get_chinese_font(size)
        return cls._fonts[size]
    
    @classmethod
    def clear(cls):
        cls._fonts = {}

def calculate_puzzle_size(grid_size, screen_width, screen_height, top_margin=80, bottom_margin=100):
    available_width = screen_width - 40
    available_height = screen_height - top_margin - bottom_margin
    
    max_piece_width = available_width // grid_size
    max_piece_height = available_height // grid_size
    
    piece_size = min(max_piece_width, max_piece_height)
    
    if piece_size < 40:
        piece_size = 40
    elif piece_size > 200:
        piece_size = 200
    
    total_size = piece_size * grid_size
    offset_x = (screen_width - total_size) // 2
    offset_y = top_margin + (available_height - total_size) // 2
    
    return {
        "piece_size": piece_size,
        "total_size": total_size,
        "offset_x": offset_x,
        "offset_y": offset_y
    }
