from functions import get_temp_colour
import pygame


class Slider:
    def __init__(self, pos, width, height, min_val, max_val, initial_val):
        self.pos = pos
        self.width = width
        self.height = height
        self.min_val = min_val
        self.max_val = max_val
        self.value = initial_val
        
    def get_label(self):
        font = pygame.font.Font(None, 24)
        text = font.render("Temperature:", True, (0, 0, 0))
        return text
    
    def draw(self, screen):
        pygame.draw.rect(screen, get_temp_colour(self.value), (*self.pos, self.width, self.height))
        handle_x = self.pos[0] + (self.value - self.min_val) / (self.max_val - self.min_val) * self.width
        pygame.draw.rect(screen, (95, 94, 94), (handle_x - 10, self.pos[1], 20, self.height))
        
    def slide_to(self, mouse_x):
        relative_x = mouse_x - self.pos[0]
        relative_x = max(0, min(self.width, relative_x))
        self.value = self.min_val + (relative_x / self.width) * (self.max_val - self.min_val)
    
    def is_in_contact(self, mouse_pos):
        if mouse_pos[0] >= self.pos[0] and mouse_pos[0] <= self.pos[0] + self.width and \
           mouse_pos[1] >= self.pos[1] and mouse_pos[1] <= self.pos[1] + self.height:
            return True
        return False