import numpy as np
import random
import pygame
import time

def draw_box(screen, WIDTH, HEIGHT):
    pygame.draw.line(screen, (74, 79, 106), (0, 0), (WIDTH, 0), 60)
    pygame.draw.line(screen, (74, 79, 106), (0, HEIGHT), (WIDTH, HEIGHT), 60)
    pygame.draw.line(screen, (74, 79, 106), (0, 0), (0, HEIGHT), 60)
    pygame.draw.line(screen, (74, 79, 106), (WIDTH, 0), (WIDTH, HEIGHT), 60) 

def display_num_balls(screen, num_balls, width):
    font = pygame.font.Font(None, 36)
    text = font.render(str(num_balls), True, (0, 0, 0))
    screen.blit(text, ((width - text.get_width()) // 2, 50))  
    
def get_grid(ball, WIDTH, HEIGHT, grid, cell_size):
    cell_x = int(ball.position[0] // cell_size)
    cell_y = int(ball.position[1] // cell_size)
    cell = (cell_x, cell_y)
    grid.setdefault(cell, []).append(ball)
    return grid

def get_velocity(temp):
    scale = 0.1
    speed = int(temp * scale)
    x_velocity = np.random.choice(np.concatenate((np.arange(-speed, 0), np.arange(1, speed + 1))))
    y_velocity = np.random.choice(np.concatenate((np.arange(-speed, 0), np.arange(1, speed + 1))))
    velocity = np.array([x_velocity, y_velocity], dtype=float)
    return velocity

def update_velocity(ball, temp):
    scale = 0.1
    current_speed = np.linalg.norm(ball.velocity)
    desired_speed = temp * scale
    sclale_factor = desired_speed / current_speed if current_speed != 0 else 0
    ball.velocity *= sclale_factor
    
def get_temp_colour(temp):
    if temp < 20:
        return  (0, 102, 204)
    elif temp < 40:
        return (102, 204, 255)
    elif temp < 60:
        return (255, 255, 204)
    elif temp < 80:   
         return (255, 153, 51)
    else:
        return (255, 51, 51)
    
def get_num_collisions(now, interval, num_collisions, collisions_per_interval, time_since_last):
    if now - time_since_last >= interval:
        collisions_per_interval = num_collisions
        time_since_last = now
        num_collisions = 0
    return num_collisions, collisions_per_interval, time_since_last

def get_pressure(collisions_per_interval):
    max_value = 130
    pressure_norm = collisions_per_interval / max_value
    pressure_value = min(int(pressure_norm * 180), 180)
    return pressure_value
    
