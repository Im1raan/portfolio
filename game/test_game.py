import os
os.environ['SDL_VIDEODRIVER'] = 'dummy'

import pygame
import sys

sys.path.insert(0, '/home/engine/project/game')

from player import Player
from enemy import Enemy
from level import Level
from constants import *

def test_imports():
    print("✓ All imports successful")

def test_player():
    player = Player(100, 400)
    assert player.rect.x == 100
    assert player.rect.y == 400
    assert player.health == 3
    assert player.on_ground == False
    print("✓ Player initialization successful")
    
    player.jump()
    assert player.vel_y == PLAYER_JUMP_STRENGTH
    print("✓ Player jump works")
    
    player.attack()
    assert player.is_attacking == True
    print("✓ Player attack works")

def test_enemy():
    enemy = Enemy(500, 400, 400, 600)
    assert enemy.rect.x == 500
    assert enemy.rect.y == 400
    assert enemy.health == 2
    print("✓ Enemy initialization successful")
    
    enemy.take_damage(1)
    assert enemy.health == 1
    print("✓ Enemy damage works")

def test_level():
    level = Level()
    assert len(level.platforms) > 0
    assert len(level.decorations) > 0
    print("✓ Level creation successful")

def test_game_loop():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    player = Player(100, 400)
    enemies = [Enemy(500, 400, 400, 600)]
    level = Level()
    
    for _ in range(10):
        player.update(level.platforms)
        for enemy in enemies:
            enemy.update(level.platforms)
    
    print("✓ Game loop runs without errors")
    pygame.quit()

if __name__ == "__main__":
    print("Testing Mechanical Knight Game...")
    print()
    
    try:
        test_imports()
        test_player()
        test_enemy()
        test_level()
        test_game_loop()
        
        print()
        print("=" * 50)
        print("ALL TESTS PASSED!")
        print("=" * 50)
        print()
        print("Game is ready to run!")
        print("To play the game, run: python main_game.py")
        
    except Exception as e:
        print(f"✗ Test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
