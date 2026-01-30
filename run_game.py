#!/usr/bin/env python3
"""
Launcher script for Mechanical Knight game
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'game'))

from main_game import Game

if __name__ == "__main__":
    print("=" * 60)
    print("MECHANICAL KNIGHT - A Mini Metroidvania")
    print("=" * 60)
    print()
    print("Controls:")
    print("  Arrow Keys / A & D - Move")
    print("  SPACE - Jump")
    print("  X - Attack")
    print("  R - Restart (after win/lose)")
    print("  ESC - Quit")
    print()
    print("Objective: Defeat all mechanical automatons!")
    print()
    print("Starting game...")
    print("=" * 60)
    print()
    
    game = Game()
    game.run()
