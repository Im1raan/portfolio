import pygame
import math
from constants import *

class Level:
    def __init__(self):
        self.platforms = []
        self.create_level()
        self.decorations = self.create_decorations()
    
    def create_level(self):
        self.platforms.append(pygame.Rect(0, 650, LEVEL_WIDTH, 70))
        
        self.platforms.append(pygame.Rect(300, 550, 200, 20))
        self.platforms.append(pygame.Rect(600, 450, 250, 20))
        self.platforms.append(pygame.Rect(200, 350, 180, 20))
        
        self.platforms.append(pygame.Rect(900, 500, 300, 20))
        self.platforms.append(pygame.Rect(1050, 350, 150, 20))
        self.platforms.append(pygame.Rect(1300, 450, 200, 20))
        
        self.platforms.append(pygame.Rect(0, 0, 20, SCREEN_HEIGHT))
        self.platforms.append(pygame.Rect(LEVEL_WIDTH - 20, 0, 20, SCREEN_HEIGHT))
    
    def create_decorations(self):
        decorations = []
        
        decorations.append({
            'type': 'tower',
            'rect': pygame.Rect(50, 450, 80, 200),
            'color': STONE_GREY
        })
        decorations.append({
            'type': 'tower',
            'rect': pygame.Rect(1400, 350, 100, 300),
            'color': STONE_GREY
        })
        
        decorations.append({
            'type': 'chain',
            'x1': 300, 'y1': 400,
            'x2': 500, 'y2': 550
        })
        decorations.append({
            'type': 'chain',
            'x1': 850, 'y1': 300,
            'x2': 1050, 'y2': 350
        })
        
        decorations.append({
            'type': 'gear',
            'x': 400, 'y': 300,
            'radius': 25,
            'color': BRONZE
        })
        decorations.append({
            'type': 'gear',
            'x': 1100, 'y': 200,
            'radius': 30,
            'color': RUST_ORANGE
        })
        decorations.append({
            'type': 'gear',
            'x': 750, 'y': 250,
            'radius': 20,
            'color': BRONZE
        })
        
        decorations.append({
            'type': 'torch',
            'x': 100, 'y': 430
        })
        decorations.append({
            'type': 'torch',
            'x': 1450, 'y': 330
        })
        decorations.append({
            'type': 'torch',
            'x': 800, 'y': 630
        })
        
        return decorations
    
    def draw(self, screen, camera_x):
        for i, decoration in enumerate(self.decorations):
            if decoration['type'] == 'tower':
                draw_x = decoration['rect'].x - camera_x
                tower_rect = pygame.Rect(draw_x, decoration['rect'].y, decoration['rect'].width, decoration['rect'].height)
                pygame.draw.rect(screen, decoration['color'], tower_rect)
                pygame.draw.rect(screen, DARK_GREY, tower_rect, 3)
                
                for brick_y in range(decoration['rect'].y, decoration['rect'].y + decoration['rect'].height, 20):
                    pygame.draw.line(screen, DARK_GREY, (draw_x, brick_y), (draw_x + decoration['rect'].width, brick_y), 1)
                for brick_x in range(0, decoration['rect'].width, 30):
                    pygame.draw.line(screen, DARK_GREY, (draw_x + brick_x, decoration['rect'].y), (draw_x + brick_x, decoration['rect'].y + decoration['rect'].height), 1)
                
                battlement_width = decoration['rect'].width // 5
                for b in range(0, decoration['rect'].width, battlement_width * 2):
                    battlement_rect = pygame.Rect(draw_x + b, decoration['rect'].y - 15, battlement_width, 15)
                    pygame.draw.rect(screen, decoration['color'], battlement_rect)
                    pygame.draw.rect(screen, DARK_GREY, battlement_rect, 2)
            
            elif decoration['type'] == 'chain':
                draw_x1 = decoration['x1'] - camera_x
                draw_x2 = decoration['x2'] - camera_x
                segments = 10
                for seg in range(segments):
                    t = seg / segments
                    x = draw_x1 + (draw_x2 - draw_x1) * t
                    y = decoration['y1'] + (decoration['y2'] - decoration['y1']) * t
                    sag = math.sin(t * math.pi) * 30
                    y += sag
                    
                    next_t = (seg + 1) / segments
                    next_x = draw_x1 + (draw_x2 - draw_x1) * next_t
                    next_y = decoration['y1'] + (decoration['y2'] - decoration['y1']) * next_t
                    next_sag = math.sin(next_t * math.pi) * 30
                    next_y += next_sag
                    
                    pygame.draw.line(screen, DARK_GREY, (int(x), int(y)), (int(next_x), int(next_y)), 3)
                    pygame.draw.circle(screen, BRONZE, (int(x), int(y)), 4)
            
            elif decoration['type'] == 'gear':
                draw_x = decoration['x'] - camera_x
                rotation = (pygame.time.get_ticks() / 50 + i * 30) % 360
                self.draw_gear(screen, (draw_x, decoration['y']), decoration['radius'], decoration['color'], rotation)
            
            elif decoration['type'] == 'torch':
                draw_x = decoration['x'] - camera_x
                torch_rect = pygame.Rect(draw_x - 4, decoration['y'], 8, 30)
                pygame.draw.rect(screen, DARK_BROWN, torch_rect)
                
                flicker = math.sin(pygame.time.get_ticks() / 100 + i) * 2
                flame_points = [
                    (draw_x, decoration['y'] - 15 + flicker),
                    (draw_x - 8, decoration['y'] + flicker),
                    (draw_x + 8, decoration['y'] + flicker)
                ]
                pygame.draw.polygon(screen, TORCH_YELLOW, flame_points)
                pygame.draw.polygon(screen, RUST_ORANGE, flame_points, 2)
                
                glow_radius = int(20 + flicker * 2)
                glow_surface = pygame.Surface((glow_radius * 2, glow_radius * 2), pygame.SRCALPHA)
                pygame.draw.circle(glow_surface, (*TORCH_YELLOW, 30), (glow_radius, glow_radius), glow_radius)
                screen.blit(glow_surface, (draw_x - glow_radius, decoration['y'] - 15 - glow_radius))
        
        for platform in self.platforms:
            draw_x = platform.x - camera_x
            platform_rect = pygame.Rect(draw_x, platform.y, platform.width, platform.height)
            pygame.draw.rect(screen, STONE_GREY, platform_rect)
            pygame.draw.rect(screen, LIGHT_GREY, platform_rect, 2)
            
            if platform.width > 100:
                for brick_x in range(0, platform.width, 40):
                    pygame.draw.line(screen, DARK_GREY, (draw_x + brick_x, platform.y), (draw_x + brick_x, platform.y + platform.height), 1)
    
    def draw_gear(self, screen, center, radius, color, rotation):
        pygame.draw.circle(screen, color, center, radius)
        pygame.draw.circle(screen, DARK_GREY, center, int(radius * 0.5))
        
        teeth = 8
        for i in range(teeth):
            angle = rotation + i * (360 / teeth)
            inner_x = center[0] + int(radius * 0.7 * math.cos(math.radians(angle)))
            inner_y = center[1] + int(radius * 0.7 * math.sin(math.radians(angle)))
            outer_x = center[0] + int(radius * 1.2 * math.cos(math.radians(angle)))
            outer_y = center[1] + int(radius * 1.2 * math.sin(math.radians(angle)))
            
            tooth_width = 8
            angle_rad = math.radians(angle)
            perp_x = -math.sin(angle_rad) * tooth_width / 2
            perp_y = math.cos(angle_rad) * tooth_width / 2
            
            tooth_points = [
                (inner_x + perp_x, inner_y + perp_y),
                (outer_x + perp_x, outer_y + perp_y),
                (outer_x - perp_x, outer_y - perp_y),
                (inner_x - perp_x, inner_y - perp_y)
            ]
            pygame.draw.polygon(screen, color, tooth_points)
            pygame.draw.polygon(screen, DARK_GREY, tooth_points, 1)
