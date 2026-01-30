import pygame
import sys
from player import Player
from enemy import Enemy
from level import Level
from constants import *

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Mechanical Knight - A Mini Metroidvania")
        self.clock = pygame.time.Clock()
        self.running = True
        self.game_state = "playing"
        
        self.level = Level()
        self.player = Player(100, 400)
        self.enemies = [
            Enemy(500, 400, 400, 600),
            Enemy(800, 200, 700, 900),
            Enemy(1100, 500, 1000, 1200)
        ]
        
        self.camera_x = 0
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and self.player.on_ground:
                    self.player.jump()
                elif event.key == pygame.K_x:
                    self.player.attack()
                elif event.key == pygame.K_r and self.game_state != "playing":
                    self.reset_game()
                elif event.key == pygame.K_ESCAPE:
                    self.running = False
    
    def update(self):
        if self.game_state != "playing":
            return
            
        keys = pygame.key.get_pressed()
        self.player.handle_input(keys)
        self.player.update(self.level.platforms)
        
        for enemy in self.enemies[:]:
            enemy.update(self.level.platforms)
            
            if self.player.is_attacking and self.player.attack_rect.colliderect(enemy.rect):
                if not enemy.hit_by_player:
                    enemy.take_damage(1)
                    enemy.hit_by_player = True
                    if enemy.health <= 0:
                        self.enemies.remove(enemy)
            else:
                enemy.hit_by_player = False
            
            if enemy.rect.colliderect(self.player.rect) and not self.player.invulnerable:
                self.player.take_damage()
        
        self.camera_x = self.player.rect.centerx - SCREEN_WIDTH // 2
        self.camera_x = max(0, min(self.camera_x, LEVEL_WIDTH - SCREEN_WIDTH))
        
        if len(self.enemies) == 0:
            self.game_state = "won"
        elif self.player.health <= 0:
            self.game_state = "lost"
    
    def draw(self):
        self.screen.fill(DARK_GREY)
        
        self.level.draw(self.screen, self.camera_x)
        
        self.player.draw(self.screen, self.camera_x)
        
        for enemy in self.enemies:
            enemy.draw(self.screen, self.camera_x)
        
        self.draw_hud()
        
        if self.game_state == "won":
            self.draw_victory_screen()
        elif self.game_state == "lost":
            self.draw_game_over_screen()
        
        pygame.display.flip()
    
    def draw_hud(self):
        health_text = self.small_font.render(f"Health: {self.player.health}/3", True, RUST_ORANGE)
        self.screen.blit(health_text, (10, 10))
        
        enemies_text = self.small_font.render(f"Enemies: {len(self.enemies)}", True, RUST_ORANGE)
        self.screen.blit(enemies_text, (10, 40))
        
        controls_text = self.small_font.render("Arrow Keys: Move | SPACE: Jump | X: Attack | ESC: Quit", True, LIGHT_GREY)
        self.screen.blit(controls_text, (10, SCREEN_HEIGHT - 30))
    
    def draw_victory_screen(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        title_text = self.font.render("VICTORY!", True, GOLD)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(title_text, title_rect)
        
        subtitle_text = self.small_font.render("All mechanical foes defeated!", True, LIGHT_GREY)
        subtitle_rect = subtitle_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(subtitle_text, subtitle_rect)
        
        restart_text = self.small_font.render("Press R to Restart or ESC to Quit", True, RUST_ORANGE)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        self.screen.blit(restart_text, restart_rect)
    
    def draw_game_over_screen(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        title_text = self.font.render("DEFEAT", True, RED)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(title_text, title_rect)
        
        subtitle_text = self.small_font.render("Your mechanical armor has failed...", True, LIGHT_GREY)
        subtitle_rect = subtitle_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(subtitle_text, subtitle_rect)
        
        restart_text = self.small_font.render("Press R to Restart or ESC to Quit", True, RUST_ORANGE)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        self.screen.blit(restart_text, restart_rect)
    
    def reset_game(self):
        self.player = Player(100, 400)
        self.enemies = [
            Enemy(500, 400, 400, 600),
            Enemy(800, 200, 700, 900),
            Enemy(1100, 500, 1000, 1200)
        ]
        self.game_state = "playing"
    
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()
