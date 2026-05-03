import pygame
from constants import *
from utils import FontManager

class LevelSelector:
    def __init__(self, screen):
        self.screen = screen
        self.levels = LEVELS
        self.selected_level = None
        self.button_rects = []
        self.title_font = None
        self.button_font = None
        self.small_font = None
        self.back_rect = None
        
    def init_fonts(self):
        self.title_font = FontManager.get_font(TITLE_FONT_SIZE)
        self.button_font = FontManager.get_font(BUTTON_FONT_SIZE)
        self.small_font = FontManager.get_font(28)
        
    def draw(self):
        self.screen.fill(DREAM_COLOR)
        
        title_text = self.title_font.render("梦境拼图修复师", True, WHITE)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 100))
        self.screen.blit(title_text, title_rect)
        
        subtitle_text = self.button_font.render("选择关卡", True, LIGHT_BLUE)
        subtitle_rect = subtitle_text.get_rect(center=(SCREEN_WIDTH // 2, 160))
        self.screen.blit(subtitle_text, subtitle_rect)
        
        button_width = 300
        button_height = 80
        button_spacing = 100
        
        start_y = 220
        
        self.button_rects = []
        
        for i, level in enumerate(self.levels):
            button_x = (SCREEN_WIDTH - button_width) // 2
            button_y = start_y + i * button_spacing
            
            button_rect = pygame.Rect(button_x, button_y, button_width, button_height)
            self.button_rects.append(button_rect)
            
            pygame.draw.rect(self.screen, DARK_BLUE, button_rect, border_radius=10)
            pygame.draw.rect(self.screen, LIGHT_BLUE, button_rect, 3, border_radius=10)
            
            level_name = self.button_font.render(level["name"], True, WHITE)
            name_rect = level_name.get_rect(center=(button_rect.centerx, button_rect.centery - 15))
            self.screen.blit(level_name, name_rect)
            
            difficulty_text = self.small_font.render(
                f"难度: {level['difficulty']} | {level['grid']}x{level['grid']}", 
                True, 
                LIGHT_BLUE
            )
            diff_rect = difficulty_text.get_rect(center=(button_rect.centerx, button_rect.centery + 15))
            self.screen.blit(difficulty_text, diff_rect)
            
    def check_click(self, mouse_pos):
        for i, rect in enumerate(self.button_rects):
            if rect.collidepoint(mouse_pos):
                return i
        return None
        
class GameUI:
    def __init__(self, screen):
        self.screen = screen
        self.hint_button_rect = None
        self.back_button_rect = None
        self.restart_button_rect = None
        self.complete_menu_rect = None
        self.next_level_rect = None
        self.replay_rect = None
        self.select_level_rect = None
        self.font = None
        self.small_font = None
        
    def init_fonts(self):
        self.font = FontManager.get_font(BUTTON_FONT_SIZE)
        self.small_font = FontManager.get_font(HINT_FONT_SIZE)
        
    def draw_buttons(self, puzzle):
        button_width = 120
        button_height = 40
        button_y = 520
        
        self.hint_button_rect = pygame.Rect(20, button_y, button_width, button_height)
        pygame.draw.rect(self.screen, PURPLE, self.hint_button_rect, border_radius=5)
        pygame.draw.rect(self.screen, WHITE, self.hint_button_rect, 2, border_radius=5)
        hint_text = self.small_font.render("提示 (H)", True, WHITE)
        hint_text_rect = hint_text.get_rect(center=self.hint_button_rect.center)
        self.screen.blit(hint_text, hint_text_rect)
        
        self.restart_button_rect = pygame.Rect(160, button_y, button_width, button_height)
        pygame.draw.rect(self.screen, DARK_BLUE, self.restart_button_rect, border_radius=5)
        pygame.draw.rect(self.screen, WHITE, self.restart_button_rect, 2, border_radius=5)
        restart_text = self.small_font.render("重置 (R)", True, WHITE)
        restart_text_rect = restart_text.get_rect(center=self.restart_button_rect.center)
        self.screen.blit(restart_text, restart_text_rect)
        
        self.back_button_rect = pygame.Rect(SCREEN_WIDTH - button_width - 20, button_y, button_width, button_height)
        pygame.draw.rect(self.screen, GRAY, self.back_button_rect, border_radius=5)
        pygame.draw.rect(self.screen, WHITE, self.back_button_rect, 2, border_radius=5)
        back_text = self.small_font.render("返回 (ESC)", True, WHITE)
        back_text_rect = back_text.get_rect(center=self.back_button_rect.center)
        self.screen.blit(back_text, back_text_rect)
        
        pieces_left = sum(1 for p in puzzle.pieces if not p.snapped)
        total_pieces = len(puzzle.pieces)
        progress_text = self.small_font.render(
            f"进度: {total_pieces - pieces_left}/{total_pieces}", 
            True, 
            WHITE
        )
        progress_rect = progress_text.get_rect(center=(SCREEN_WIDTH // 2, button_y - 30))
        self.screen.blit(progress_text, progress_rect)
        
    def draw_level_title(self, level_name):
        title_text = self.font.render(f"关卡: {level_name}", True, WHITE)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 40))
        self.screen.blit(title_text, title_rect)
        
    def draw_complete_menu(self, screen, level_index, max_level):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        
        menu_width = 400
        menu_height = 300
        menu_x = (SCREEN_WIDTH - menu_width) // 2
        menu_y = (SCREEN_HEIGHT - menu_height) // 2
        
        self.complete_menu_rect = pygame.Rect(menu_x, menu_y, menu_width, menu_height)
        pygame.draw.rect(screen, DREAM_COLOR, self.complete_menu_rect, border_radius=15)
        pygame.draw.rect(screen, WHITE, self.complete_menu_rect, 3, border_radius=15)
        
        title_text = self.font.render("梦境修复完成!", True, YELLOW)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, menu_y + 50))
        screen.blit(title_text, title_rect)
        
        button_width = 200
        button_height = 50
        button_x = (SCREEN_WIDTH - button_width) // 2
        
        if level_index < max_level - 1:
            self.next_level_rect = pygame.Rect(button_x, menu_y + 100, button_width, button_height)
            pygame.draw.rect(screen, GREEN, self.next_level_rect, border_radius=10)
            pygame.draw.rect(screen, WHITE, self.next_level_rect, 2, border_radius=10)
            next_text = self.small_font.render("下一关", True, WHITE)
            next_rect = next_text.get_rect(center=self.next_level_rect.center)
            screen.blit(next_text, next_rect)
            
        self.replay_rect = pygame.Rect(button_x, menu_y + 160, button_width, button_height)
        pygame.draw.rect(screen, DARK_BLUE, self.replay_rect, border_radius=10)
        pygame.draw.rect(screen, WHITE, self.replay_rect, 2, border_radius=10)
        replay_text = self.small_font.render("重新玩", True, WHITE)
        replay_rect = replay_text.get_rect(center=self.replay_rect.center)
        screen.blit(replay_text, replay_rect)
        
        self.select_level_rect = pygame.Rect(button_x, menu_y + 220, button_width, button_height)
        pygame.draw.rect(screen, GRAY, self.select_level_rect, border_radius=10)
        pygame.draw.rect(screen, WHITE, self.select_level_rect, 2, border_radius=10)
        select_text = self.small_font.render("选择关卡", True, WHITE)
        select_rect = select_text.get_rect(center=self.select_level_rect.center)
        screen.blit(select_text, select_rect)
