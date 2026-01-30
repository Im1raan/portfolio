import os
os.environ['SDL_VIDEODRIVER'] = 'dummy'

import pygame
import sys

sys.path.insert(0, '/home/engine/project/game')

from main_game import Game

def test_full_game_cycle():
    print("Testing full game cycle...")
    
    game = Game()
    
    assert game.game_state == "playing"
    assert game.player.health == 3
    assert len(game.enemies) == 3
    print("✓ Game initialized correctly")
    
    for _ in range(100):
        game.update()
        game.draw()
    print("✓ Game runs for 100 frames without errors")
    
    while len(game.enemies) > 0:
        enemy = game.enemies[0]
        enemy.health = 0
        game.enemies.remove(enemy)
    
    game.update()
    assert game.game_state == "won"
    print("✓ Win condition works correctly")
    
    game.reset_game()
    assert game.game_state == "playing"
    assert len(game.enemies) == 3
    print("✓ Game reset works correctly")
    
    game.player.health = 0
    game.update()
    assert game.game_state == "lost"
    print("✓ Lose condition works correctly")
    
    print()
    print("=" * 50)
    print("INTEGRATION TEST PASSED!")
    print("=" * 50)
    print()
    print("The game is fully functional and ready to play!")

if __name__ == "__main__":
    try:
        test_full_game_cycle()
    except Exception as e:
        print(f"✗ Integration test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
