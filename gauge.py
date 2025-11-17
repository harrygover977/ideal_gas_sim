import pygame
import math

class Gauge:
    def __init__(self, pressure_val, position, size, radius):
        self.pressure_val = pressure_val
        self.position = position  # (x, y)
        self.size = size  # (width, height)
        self.radius = radius
        
        self.start_x = self.position[0] + self.size[0] // 2
        self.start_y = self.position[1] + self.size[1] // 2
        
    def draw(self, screen):
        
        end_x = self.start_x + self.radius * math.cos(math.radians(180 - self.pressure_val))
        end_y = self.start_y - self.radius * math.sin(math.radians(180 - self.pressure_val))
        
        pygame.draw.arc(screen, "black", 
                        (self.position[0], self.position[1], self.size[0], self.size[1]), 0, math.pi, 5)
        pygame.draw.line(screen, "black", 
                         (self.position[0], self.position[1] + self.size[1] // 2),
                         (self.position[0] + self.size[0], self.position[1] + self.size[1] // 2), 5)
        pygame.draw.line(screen, "red",(self.start_x, self.start_y),(end_x, end_y), 3)
        
    def get_label(self):
        font = pygame.font.Font(None, 24)
        text = font.render("P", True, "red")
        return text