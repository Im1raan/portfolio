# Mechanical Knight - A Mini Metroidvania

A mini metroidvania-style game with a mechanical medieval theme, built with Pygame.

## Story
You are a mechanical knight in a world of steam, gears, and ancient stone castles. Defeat the rogue automatons that patrol the mechanical fortress.

## Features
- Mechanical knight player character with smooth movement and combat
- Three mechanical automaton enemies with patrol AI
- Platforming gameplay with stone platforms and mechanical architecture
- Atmospheric medieval-mechanical theme with gears, chains, and torches
- Health system with invulnerability frames
- Win/lose conditions

## Controls
- **Arrow Keys / A & D**: Move left and right
- **SPACE**: Jump
- **X**: Attack
- **R**: Restart (after win/lose)
- **ESC**: Quit game

## How to Play
1. Navigate the mechanical fortress using platforms
2. Attack enemies by pressing X when near them
3. Avoid enemy contact to preserve your health (3 hearts)
4. Defeat all three mechanical automatons to win
5. Don't let your health reach zero!

## Installation & Running

### Requirements
- Python 3.7+
- Pygame

### Setup
```bash
pip install pygame
```

### Run the game
```bash
cd game
python main_game.py
```

## Game Design

### Visual Theme
- **Color Palette**: Grey stone, rust/bronze metals, magical torchlight
- **Architecture**: Stone castles, towers, mechanical elements
- **Characters**: Geometric shapes representing knights and automatons
- **Decorations**: Animated gears, hanging chains, flickering torches

### Gameplay
- Simple metroidvania-style platformer
- Combat-focused gameplay
- Enemy patrol patterns
- Health and damage system
- Victory by defeating all enemies

## Technical Details
- Built with Pygame
- 60 FPS gameplay
- Camera system that follows the player
- Collision detection for platforms and entities
- Modular code structure (separate files for player, enemies, level, etc.)

## Project Structure
```
game/
├── main_game.py    # Main game loop and state management
├── player.py       # Player character class
├── enemy.py        # Enemy automaton class
├── level.py        # Level platforms and decorations
├── constants.py    # Game constants and colors
└── README.md       # This file
```

## Credits
Created as a mini metroidvania game demonstration with mechanical medieval aesthetics.
