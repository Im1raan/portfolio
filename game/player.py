import pygame
from constants import *

class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 40, 60)
        self.vel_x = 0
        self.vel_y = 0
        self.on_ground = False
        self.facing_right = True
        self.health = 3
        self.is_attacking = False
        self.attack_timer = 0
        self.attack_duration = 15
        self.attack_rect = pygame.Rect(0, 0, 50, 40)
        self.invulnerable = False
        self.invulnerable_timer = 0
        self.invulnerable_duration = 60
    
    def handle_input(self, keys):
        self.vel_x = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vel_x = -PLAYER_SPEED
            self.facing_right = False
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vel_x = PLAYER_SPEED
            self.facing_right = True
    
    def jump(self):
        self.vel_y = PLAYER_JUMP_STRENGTH
        self.on_ground = False
    
    def attack(self):
        if not self.is_attacking:
            self.is_attacking = True
            self.attack_timer = self.attack_duration
    
    def take_damage(self):
        self.health -= 1
        self.invulnerable = True
        self.invulnerable_timer = self.invulnerable_duration
    
    def update(self, platforms):
        if self.is_attacking:
            self.attack_timer -= 1
            if self.attack_timer <= 0:
                self.is_attacking = False
        
        if self.invulnerable:
            self.invulnerable_timer -= 1
            if self.invulnerable_timer <= 0:
                self.invulnerable = False
        
        self.vel_y += GRAVITY
        if self.vel_y > MAX_FALL_SPEED:
            self.vel_y = MAX_FALL_SPEED
        
        self.rect.x += self.vel_x
        self.check_collision_x(platforms)
        
        self.rect.y += self.vel_y
        self.on_ground = False
        self.check_collision_y(platforms)
        
        if self.is_attacking:
            if self.facing_right:
                self.attack_rect.midleft = self.rect.midright
            else:
                self.attack_rect.midright = self.rect.midleft
    
    def check_collision_x(self, platforms):
        for platform in platforms:
            if self.rect.colliderect(platform):
                if self.vel_x > 0:
                    self.rect.right = platform.left
                elif self.vel_x < 0:
                    self.rect.left = platform.right
    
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
        
        if self.invulnerable and (self.invulnerable_timer // 5) % 2 == 0:
            return
        
        body_rect = pygame.Rect(draw_x + 8, self.rect.y + 15, 24, 35)
        pygame.draw.rect(screen, STONE_GREY, body_rect)
        pygame.draw.rect(screen, DARK_GREY, body_rect, 2)
        
        head_rect = pygame.Rect(draw_x + 10, self.rect.y + 5, 20, 20)
        pygame.draw.rect(screen, BRONZE, head_rect)
        pygame.draw.rect(screen, RUST_ORANGE, head_rect, 2)
        
        visor_width = 12
        visor_height = 4
        visor_x = draw_x + 14
        visor_y = self.rect.y + 12
        pygame.draw.rect(screen, TORCH_YELLOW, (visor_x, visor_y, visor_width, visor_height))
        
        shoulder_size = 6
        pygame.draw.rect(screen, RUST_ORANGE, (draw_x + 5, self.rect.y + 15, shoulder_size, shoulder_size))
        pygame.draw.rect(screen, RUST_ORANGE, (draw_x + 29, self.rect.y + 15, shoulder_size, shoulder_size))
        
        gear_center_left = (draw_x + 8, self.rect.y + 35)
        gear_center_right = (draw_x + 32, self.rect.y + 35)
        self.draw_gear(screen, gear_center_left, 4, BRONZE)
        self.draw_gear(screen, gear_center_right, 4, BRONZE)
        
        if self.facing_right:
            arm_rect = pygame.Rect(draw_x + 32, self.rect.y + 25, 10, 8)
        else:
            arm_rect = pygame.Rect(draw_x - 2, self.rect.y + 25, 10, 8)
        pygame.draw.rect(screen, STONE_GREY, arm_rect)
        
        if self.is_attacking:
            if self.facing_right:
                weapon_points = [
                    (draw_x + 42, self.rect.y + 27),
                    (draw_x + 52, self.rect.y + 25),
                    (draw_x + 52, self.rect.y + 35),
                    (draw_x + 42, self.rect.y + 33)
                ]
            else:
                weapon_points = [
                    (draw_x - 2, self.rect.y + 27),
                    (draw_x - 12, self.rect.y + 25),
                    (draw_x - 12, self.rect.y + 35),
                    (draw_x - 2, self.rect.y + 33)
                ]
            pygame.draw.polygon(screen, LIGHT_GREY, weapon_points)
            pygame.draw.polygon(screen, WHITE, weapon_points, 2)
    
    def draw_gear(self, screen, center, radius, color):
        pygame.draw.circle(screen, color, center, radius)
        teeth = 8
        for i in range(teeth):
            angle = i * (360 / teeth)
            import math
            tooth_x = center[0] + int(radius * 1.5 * math.cos(math.radians(angle)))
            tooth_y = center[1] + int(radius * 1.5 * math.sin(math.radians(angle)))
            pygame.draw.circle(screen, color, (tooth_x, tooth_y), 2)
