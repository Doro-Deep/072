import pygame
import random
from constants import *

class PuzzlePiece:
    def __init__(self, image, row, col, correct_row, correct_col, size):
        self.image = image
        self.row = row
        self.col = col
        self.correct_row = correct_row
        self.correct_col = correct_col
        self.size = size
        self.rect = pygame.Rect(col * size, row * size, size, size)
        self.dragging = False
        self.snapped = False
        
    def draw(self, surface, offset_x=0, offset_y=0):
        if self.snapped:
            draw_rect = pygame.Rect(
                self.correct_col * self.size + offset_x,
                self.correct_row * self.size + offset_y,
                self.size,
                self.size
            )
            surface.blit(self.image, draw_rect)
            pygame.draw.rect(surface, GREEN, draw_rect, 2)
        elif self.dragging:
            mouse_pos = pygame.mouse.get_pos()
            draw_rect = pygame.Rect(
                mouse_pos[0] - self.size // 2,
                mouse_pos[1] - self.size // 2,
                self.size,
                self.size
            )
            surface.blit(self.image, draw_rect)
            pygame.draw.rect(surface, YELLOW, draw_rect, 3)
        else:
            draw_rect = pygame.Rect(
                self.col * self.size + offset_x,
                self.row * self.size + offset_y,
                self.size,
                self.size
            )
            surface.blit(self.image, draw_rect)
            pygame.draw.rect(surface, GRAY, draw_rect, 1)

class Puzzle:
    def __init__(self, level_data):
        self.level_data = level_data
        self.grid_size = level_data["grid"]
        self.image_path = level_data["image"]
        self.pieces = []
        self.dragged_piece = None
        self.hint_active = False
        self.hint_timer = 0
        self.completed = False
        self.animation_timer = 0
        self.particles = []
        self.puzzle_offset_x = (SCREEN_WIDTH - self.grid_size * GRID_SIZE) // 2
        self.puzzle_offset_y = (SCREEN_HEIGHT - self.grid_size * GRID_SIZE) // 2 - 50
        
    def load_image(self):
        try:
            original = pygame.image.load(self.image_path).convert()
        except:
            original = pygame.Surface((self.grid_size * GRID_SIZE, self.grid_size * GRID_SIZE))
            original.fill(LIGHT_BLUE)
            for i in range(self.grid_size):
                for j in range(self.grid_size):
                    color = (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255))
                    pygame.draw.rect(original, color, (j * GRID_SIZE, i * GRID_SIZE, GRID_SIZE, GRID_SIZE))
                    font = pygame.font.Font(None, 48)
                    text = font.render(f"{i*self.grid_size + j + 1}", True, WHITE)
                    text_rect = text.get_rect(center=(j * GRID_SIZE + GRID_SIZE//2, i * GRID_SIZE + GRID_SIZE//2))
                    original.blit(text, text_rect)
        
        scaled_width = self.grid_size * GRID_SIZE
        scaled_height = self.grid_size * GRID_SIZE
        self.image = pygame.transform.scale(original, (scaled_width, scaled_height))
        
    def create_pieces(self):
        positions = []
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                positions.append((i, j))
        
        random.shuffle(positions)
        
        pos_idx = 0
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                piece_image = pygame.Surface((GRID_SIZE, GRID_SIZE))
                piece_image.blit(self.image, (0, 0), (j * GRID_SIZE, i * GRID_SIZE, GRID_SIZE, GRID_SIZE))
                
                current_row, current_col = positions[pos_idx]
                pos_idx += 1
                
                piece = PuzzlePiece(
                    piece_image,
                    current_row,
                    current_col,
                    i,
                    j,
                    GRID_SIZE
                )
                self.pieces.append(piece)
                
    def check_click(self, mouse_pos):
        if self.completed:
            return
            
        adjusted_pos = (
            mouse_pos[0] - self.puzzle_offset_x,
            mouse_pos[1] - self.puzzle_offset_y
        )
        
        for piece in reversed(self.pieces):
            if not piece.snapped and not piece.dragging:
                piece_rect = pygame.Rect(
                    piece.col * piece.size,
                    piece.row * piece.size,
                    piece.size,
                    piece.size
                )
                if piece_rect.collidepoint(adjusted_pos):
                    piece.dragging = True
                    self.dragged_piece = piece
                    self.pieces.remove(piece)
                    self.pieces.append(piece)
                    return
                    
    def check_release(self, mouse_pos):
        if self.dragged_piece:
            self.dragged_piece.dragging = False
            
            adjusted_pos = (
                mouse_pos[0] - self.puzzle_offset_x,
                mouse_pos[1] - self.puzzle_offset_y
            )
            
            col = adjusted_pos[0] // GRID_SIZE
            row = adjusted_pos[1] // GRID_SIZE
            
            if 0 <= col < self.grid_size and 0 <= row < self.grid_size:
                is_correct = (row == self.dragged_piece.correct_row and col == self.dragged_piece.correct_col)
                
                if is_correct:
                    self.dragged_piece.snapped = True
                    self.dragged_piece.row = row
                    self.dragged_piece.col = col
                else:
                    can_move = True
                    for piece in self.pieces:
                        if piece != self.dragged_piece and piece.row == row and piece.col == col:
                            can_move = False
                            break
                    
                    if can_move:
                        self.dragged_piece.row = row
                        self.dragged_piece.col = col
                        
            self.dragged_piece = None
            self.check_completion()
            
    def check_completion(self):
        all_snapped = all(piece.snapped for piece in self.pieces)
        if all_snapped and not self.completed:
            self.completed = True
            self.create_particles()
            
    def create_particles(self):
        self.particles = []
        for _ in range(50):
            particle = {
                "x": random.randint(self.puzzle_offset_x, self.puzzle_offset_x + self.grid_size * GRID_SIZE),
                "y": random.randint(self.puzzle_offset_y, self.puzzle_offset_y + self.grid_size * GRID_SIZE),
                "vx": random.uniform(-5, 5),
                "vy": random.uniform(-10, -2),
                "life": 100,
                "color": (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255)),
                "size": random.randint(3, 8)
            }
            self.particles.append(particle)
            
    def update_particles(self):
        for particle in self.particles[:]:
            particle["x"] += particle["vx"]
            particle["y"] += particle["vy"]
            particle["vy"] += 0.2
            particle["life"] -= 1
            if particle["life"] <= 0:
                self.particles.remove(particle)
                
    def show_hint(self):
        if self.hint_active:
            return
            
        for piece in self.pieces:
            if not piece.snapped:
                self.hint_active = True
                self.hint_timer = 180
                self.hint_piece = piece
                break
                
    def update(self):
        if self.hint_active:
            self.hint_timer -= 1
            if self.hint_timer <= 0:
                self.hint_active = False
                
        if self.completed:
            self.animation_timer += 1
            self.update_particles()
            
    def draw(self, surface):
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                grid_rect = pygame.Rect(
                    self.puzzle_offset_x + j * GRID_SIZE,
                    self.puzzle_offset_y + i * GRID_SIZE,
                    GRID_SIZE,
                    GRID_SIZE
                )
                pygame.draw.rect(surface, GRAY, grid_rect, 1)
                
        for piece in self.pieces:
            if not piece.dragging:
                piece.draw(surface, self.puzzle_offset_x, self.puzzle_offset_y)
                
        for piece in self.pieces:
            if piece.dragging:
                piece.draw(surface, self.puzzle_offset_x, self.puzzle_offset_y)
                
        if self.hint_active and self.hint_piece:
            correct_rect = pygame.Rect(
                self.puzzle_offset_x + self.hint_piece.correct_col * GRID_SIZE,
                self.puzzle_offset_y + self.hint_piece.correct_row * GRID_SIZE,
                GRID_SIZE,
                GRID_SIZE
            )
            alpha = int(128 * abs(pygame.time.get_ticks() % 1000 - 500) / 500)
            hint_surface = pygame.Surface((GRID_SIZE, GRID_SIZE), pygame.SRCALPHA)
            hint_surface.fill((255, 255, 0, alpha))
            surface.blit(hint_surface, correct_rect)
            pygame.draw.rect(surface, YELLOW, correct_rect, 3)
            
        if self.completed:
            for particle in self.particles:
                pygame.draw.circle(
                    surface,
                    particle["color"],
                    (int(particle["x"]), int(particle["y"])),
                    particle["size"]
                )
