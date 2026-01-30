import pygame
import math
from constants import *

class Enemy:
    def __init__(self, x, y, patrol_left, patrol_right):
        self.rect = pygame.Rect(x, y, 35, 50)
        self.vel_x = ENEMY_SPEED
        self.vel_y = 0
        self.patrol_left = patrol_left
        self.patrol_right = patrol_right
        self.facing_right = True
        self.health = 2
        self.on_ground = False
        self.hit_by_player = False
        self.animation_offset = 0
    
    def update(self, platforms):
        self.animation_offset += 0.1
        
        self.vel_y += GRAVITY
        if self.vel_y > MAX_FALL_SPEED:
            self.vel_y = MAX_FALL_SPEED
        
        if self.rect.left <= self.patrol_left:
            self.vel_x = ENEMY_SPEED
            self.facing_right = True
        elif self.rect.right >= self.patrol_right:
            self.vel_x = -ENEMY_SPEED
            self.facing_right = False
        
        self.rect.x += self.vel_x
        self.check_collision_x(platforms)
        
        self.rect.y += self.vel_y
        self.on_ground = False
        self.check_collision_y(platforms)
    
    def take_damage(self, damage):
        self.health -= damage
    
    def check_collision_x(self, platforms):
        for platform in platforms:
            if self.rect.colliderect(platform):
                if self.vel_x > 0:
                    self.rect.right = platform.left
                    self.vel_x = -ENEMY_SPEED
                    self.facing_right = False
                elif self.vel_x < 0:
                    self.rect.left = platform.right
                    self.vel_x = ENEMY_SPEED
                    self.facing_right = True
    
    def check_collision_y(self, platforms):
        for platform in platforms:
            if self.rect.colliderect(platform):
                if self.vel_y > 0:
                    self.rect.bottom = platform.top
                    self.vel_y = 0
                    self.on_ground = True
                elif self.vel_y < 0:
                    self.rect.top = platform.bottom
                    self.vel_y = 0
    
    def draw(self, screen, camera_x):
        draw_x = self.rect.x - camera_x
        
        body_rect = pygame.Rect(draw_x + 6, self.rect.y + 12, 23, 30)
        pygame.draw.rect(screen, DARK_BROWN, body_rect)
        pygame.draw.rect(screen, RUST_ORANGE, body_rect, 2)
        
        head_size = 16
        head_rect = pygame.Rect(draw_x + 10, self.rect.y + 3, head_size, head_size)
        pygame.draw.rect(screen, RUST_ORANGE, head_rect)
        pygame.draw.rect(screen, BRONZE, head_rect, 2)
        
        eye_offset = int(math.sin(self.animation_offset) * 2)
        if self.facing_right:
            eye_x = draw_x + 20 + eye_offset
        else:
            eye_x = draw_x + 13 - eye_offset
        eye_y = self.rect.y + 9
        pygame.draw.circle(screen, RED, (eye_x, eye_y), 3)
        pygame.draw.circle(screen, TORCH_YELLOW, (eye_x, eye_y), 1)
        
        gear_center = (draw_x + 17, self.rect.y + 27)
        self.draw_gear(screen, gear_center, 5, BRONZE, self.animation_offset)
        
        spike_points = [
            (draw_x + 10, self.rect.y + 7),
            (draw_x + 14, self.rect.y + 2),
            (draw_x + 18, self.rect.y + 7)
        ]
        pygame.draw.polygon(screen, STEEL_BLUE, spike_points)
        
        leg_width = 8
        leg_height = 8
        pygame.draw.rect(screen, DARK_BROWN, (draw_x + 9, self.rect.y + 42, leg_width, leg_height))
        pygame.draw.rect(screen, DARK_BROWN, (draw_x + 19, self.rect.y + 42, leg_width, leg_height))
        
        if self.health == 1:
            spark_x = draw_x + 17 + int(math.sin(self.animation_offset * 3) * 3)
            spark_y = self.rect.y + 20 + int(math.cos(self.animation_offset * 3) * 3)
            pygame.draw.circle(screen, TORCH_YELLOW, (spark_x, spark_y), 2)
    
    def draw_gear(self, screen, center, radius, color, rotation):
        pygame.draw.circle(screen, color, center, radius)
        pygame.draw.circle(screen, DARK_GREY, center, radius - 2)
        
        teeth = 6
        for i in range(teeth):
            angle = rotation + i * (360 / teeth)
            tooth_x = center[0] + int(radius * 1.3 * math.cos(math.radians(angle * 10)))
            tooth_y = center[1] + int(radius * 1.3 * math.sin(math.radians(angle * 10)))
            pygame.draw.circle(screen, color, (tooth_x, tooth_y), 2)
