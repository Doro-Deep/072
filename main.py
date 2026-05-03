import pygame
import sys
from constants import *
from puzzle import Puzzle
from levels import LevelSelector, GameUI

class DreamPuzzleGame:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("梦境拼图修复师")
        
        self.clock = pygame.time.Clock()
        self.running = True
        self.game_state = "menu"
        
        self.current_level = 0
        self.puzzle = None
        self.level_selector = LevelSelector(self.screen)
        self.game_ui = GameUI(self.screen)
        
        self.init_fonts()
        
    def init_fonts(self):
        self.level_selector.init_fonts()
        self.game_ui.init_fonts()
        
    def start_level(self, level_index):
        self.current_level = level_index
        level_data = LEVELS[level_index]
        
        self.puzzle = Puzzle(level_data)
        self.puzzle.load_image()
        self.puzzle.create_pieces()
        
        self.game_state = "playing"
        
    def reset_level(self):
        if self.puzzle:
            level_data = LEVELS[self.current_level]
            self.puzzle = Puzzle(level_data)
            self.puzzle.load_image()
            self.puzzle.create_pieces()
            
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    mouse_pos = pygame.mouse.get_pos()
                    
                    if self.game_state == "menu":
                        clicked_level = self.level_selector.check_click(mouse_pos)
                        if clicked_level is not None:
                            self.start_level(clicked_level)
                            
                    elif self.game_state == "playing":
                        if self.puzzle and not self.puzzle.completed:
                            if self.game_ui.hint_button_rect and self.game_ui.hint_button_rect.collidepoint(mouse_pos):
                                self.puzzle.show_hint()
                            elif self.game_ui.restart_button_rect and self.game_ui.restart_button_rect.collidepoint(mouse_pos):
                                self.reset_level()
                            elif self.game_ui.back_button_rect and self.game_ui.back_button_rect.collidepoint(mouse_pos):
                                self.game_state = "menu"
                            else:
                                self.puzzle.check_click(mouse_pos)
                                
                    elif self.game_state == "complete":
                        if self.game_ui.next_level_rect and self.game_ui.next_level_rect.collidepoint(mouse_pos):
                            if self.current_level < len(LEVELS) - 1:
                                self.start_level(self.current_level + 1)
                        elif self.game_ui.replay_rect and self.game_ui.replay_rect.collidepoint(mouse_pos):
                            self.reset_level()
                            self.game_state = "playing"
                        elif self.game_ui.select_level_rect and self.game_ui.select_level_rect.collidepoint(mouse_pos):
                            self.game_state = "menu"
                            
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    mouse_pos = pygame.mouse.get_pos()
                    
                    if self.game_state == "playing" and self.puzzle:
                        self.puzzle.check_release(mouse_pos)
                        
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.game_state == "playing":
                        self.game_state = "menu"
                        
                elif event.key == pygame.K_h:
                    if self.game_state == "playing" and self.puzzle:
                        self.puzzle.show_hint()
                        
                elif event.key == pygame.K_r:
                    if self.game_state == "playing":
                        self.reset_level()
                        
    def update(self):
        if self.game_state == "playing" and self.puzzle:
            self.puzzle.update()
            
            if self.puzzle.completed:
                self.game_state = "complete"
                
    def draw(self):
        self.screen.fill(LIGHT_BLUE)
        
        if self.game_state == "menu":
            self.level_selector.draw()
            
        elif self.game_state == "playing" or self.game_state == "complete":
            if self.puzzle:
                self.draw_gradient_background()
                self.puzzle.draw(self.screen)
                self.game_ui.draw_level_title(LEVELS[self.current_level]["name"])
                self.game_ui.draw_buttons(self.puzzle)
                
            if self.game_state == "complete":
                self.game_ui.draw_complete_menu(self.screen, self.current_level, len(LEVELS))
                
        pygame.display.flip()
        
    def draw_gradient_background(self):
        top_color = (180, 100, 255)
        bottom_color = (100, 50, 200)
        
        for y in range(SCREEN_HEIGHT):
            ratio = y / SCREEN_HEIGHT
            r = int(top_color[0] * (1 - ratio) + bottom_color[0] * ratio)
            g = int(top_color[1] * (1 - ratio) + bottom_color[1] * ratio)
            b = int(top_color[2] * (1 - ratio) + bottom_color[2] * ratio)
            pygame.draw.line(self.screen, (r, g, b), (0, y), (SCREEN_WIDTH, y))
            
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
            
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = DreamPuzzleGame()
    game.run()
