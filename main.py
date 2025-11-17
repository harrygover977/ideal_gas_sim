from ball import Ball
from functions import draw_box, display_num_balls, get_grid, get_velocity, update_velocity, get_num_collisions, get_pressure
import pygame
from sys import exit
from slider import Slider
from gauge import Gauge
import numpy as np
import random
import time

pygame.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
running = True

balls = []
grid = {}
n_offset = [(-1, -1), (-1, 0), (-1, 1),
                    (0, -1),  (0, 0),  (0, 1),
                    (1, -1),  (1, 0),  (1, 1)]
cell_size = 100
num_balls = 0
num_collisions = 0
interval = 2
collisions_per_interval = 0
time_since_last = 0
frames = 0

temp_slider = Slider((50, 75), 200, 20, 10, 100, 50)
pressure_gauge = Gauge(0, (550, 50), (175, 150), 60)
        
while running:
    
    frames += 1
    current_time = time.time()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.MOUSEMOTION:
            if pygame.mouse.get_pressed()[0]:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                if temp_slider.is_in_contact((mouse_x, mouse_y)):
                    temp_slider.slide_to(mouse_x)
                    
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            if not temp_slider.is_in_contact((mouse_x, mouse_y)):
                position = np.array([mouse_x, mouse_y], dtype=float)
                velocity = get_velocity(temp_slider.value)
                ball = Ball(velocity, position, temp_slider.value)
                balls.append(ball)
                num_balls += 1
        
    screen.fill((210, 210, 220))
    draw_box(screen, WIDTH, HEIGHT)

    pressure_label = pressure_gauge.get_label()
    screen.blit(pressure_label, (675, 75))

    grid.clear()
    for ball in balls:
        get_grid(ball, WIDTH, HEIGHT, grid, cell_size)
        
        cell_x = int(ball.position[0] // cell_size)
        cell_y = int(ball.position[1] // cell_size)
        
        ball.temperature = temp_slider.value
        ball.draw(screen)
        update_velocity(ball, temp_slider.value)
        ball.update_position()
        is_collision = ball.check_wall_collision(WIDTH, HEIGHT)
        for dx, dy in n_offset:
            n_cell = (cell_x + dx, cell_y + dy)
            if n_cell in grid:
                for other_ball in grid[n_cell]:
                    if other_ball != ball:
                        ball.check_ball_collision(other_ball)
        
        if is_collision:
            num_collisions += 1
        
    num_collisions, collisions_per_interval, time_since_last = get_num_collisions(current_time, interval, num_collisions, collisions_per_interval, time_since_last)
    pressure_gauge.pressure_val = get_pressure(collisions_per_interval)
    
    if pressure_gauge.pressure_val != 0 and pressure_gauge.pressure_val != 180:
        if frames % 10 == 0:
            pressure_gauge.pressure_val += 1
        else:
            pressure_gauge.pressure_val -= 1
    
    display_num_balls(screen, num_balls, WIDTH)
    temp_slider.draw(screen)
    temp_label = temp_slider.get_label()
    screen.blit(temp_label, (temp_slider.pos[0], temp_slider.pos[1] - 25))
    pressure_gauge.draw(screen)
        
    clock.tick(60)
    pygame.display.update()