from functions import get_temp_colour
import pygame
import numpy as np

class Ball:
    def __init__(self, velocity, position, temperature, radius=15):
        self.velocity = velocity
        self.position = position
        self.radius = radius
        self.temperature = temperature
        
    def draw(self, screen):
        pygame.draw.circle(screen, get_temp_colour(self.temperature), (int(self.position[0]), int(self.position[1])), self.radius)
        
    def update_position(self):
        self.position += self.velocity
        
    def check_wall_collision(self, width, height):
        if self.position[0] <= 45 and self.velocity[0] < 0 or self.position[0] >= width - 45 and self.velocity[0] > 0:
            self.velocity[0] = -self.velocity[0]
            return True
        if self.position[1] <= 45 and self.velocity[1] < 0 or self.position[1] >= height - 45 and self.velocity[1] > 0:
            self.velocity[1] = -self.velocity[1]
            return True
            
    def check_ball_collision(self, other_ball):
        d = self.position - other_ball.position
        distance = np.linalg.norm(d)
        if distance == 0:
            return
        
        n = d / distance
        
        if distance < self.radius + other_ball.radius:
            v1n = np.dot(self.velocity, n)
            v2n = np.dot(other_ball.velocity, n)
            
            if v1n - v2n < 0:
                self.velocity += (v2n - v1n) * n
                other_ball.velocity += (v1n - v2n) * n