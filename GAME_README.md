# Mechanical Knight - Mini Metroidvania Game

![Game Theme](https://img.shields.io/badge/Theme-Mechanical%20Medieval-orange)
![Python](https://img.shields.io/badge/Python-3.7%2B-blue)
![Pygame](https://img.shields.io/badge/Pygame-2.0%2B-green)

A mini metroidvania-style platformer game with a mechanical medieval theme. Navigate stone castles, defeat mechanical automatons, and master the art of mechanical combat!

## 🎮 Game Features

### Core Gameplay
- **Metroidvania-style platforming** with smooth movement and jumping
- **Combat system** with attack mechanics and invulnerability frames
- **Enemy AI** with patrol patterns and collision-based damage
- **Health system** - Start with 3 hearts, lose health when hit
- **Win/Lose conditions** - Defeat all enemies to win, or lose all health

### Visual Theme: Mechanical Medieval
- **Color Palette**: Grey stone, rust/bronze metals, magical torchlight
- **Architecture**: Stone castles with towers and platforms
- **Mechanical Elements**: Animated gears, hanging chains, steam aesthetic
- **Characters**: Geometric-style mechanical knights and automatons

### Technical Features
- 60 FPS smooth gameplay
- Camera system that follows the player
- Collision detection for platforms and entities
- Multiple enemy types with different patrol zones
- Particle-like effects for combat feedback
- Animated decorative elements (gears, torches, chains)

## 🕹️ Controls

| Input | Action |
|-------|--------|
| **← / A** | Move Left |
| **→ / D** | Move Right |
| **SPACE** | Jump |
| **X** | Attack |
| **R** | Restart (after game over) |
| **ESC** | Quit Game |

## 📦 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Quick Start

1. **Clone or download the repository**

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the game**
   ```bash
   # Option 1: Using the launcher script
   python run_game.py
   
   # Option 2: Direct from game directory
   cd game
   python main_game.py
   ```

## 🎯 How to Play

### Objective
Defeat all three mechanical automatons patrolling the mechanical fortress to achieve victory!

### Gameplay Tips
1. **Movement**: Use arrow keys or A/D to move, SPACE to jump
2. **Combat**: Press X when near enemies to attack them
3. **Health**: You have 3 hearts - avoid enemy contact!
4. **Invulnerability**: After taking damage, you briefly flash and can't be hurt
5. **Enemy Patterns**: Enemies patrol between set points - learn their paths
6. **Platforming**: Use the stone platforms to reach higher areas and avoid enemies

### Win Condition
Defeat all 3 mechanical automatons without losing all your health.

### Lose Condition
Your health reaches zero.

## 🏗️ Project Structure

```
project/
├── game/
│   ├── __init__.py          # Package initialization
│   ├── main_game.py         # Main game loop and state management
│   ├── player.py            # Player character class
│   ├── enemy.py             # Enemy automaton class
│   ├── level.py             # Level platforms and decorations
│   ├── constants.py         # Game constants and color definitions
│   ├── test_game.py         # Unit tests for game components
│   └── README.md            # Game-specific documentation
├── run_game.py              # Game launcher script
├── requirements.txt         # Python dependencies
├── main.py                  # Flask portfolio app (separate)
└── GAME_README.md          # This file
```

## 🎨 Game Design

### Visual Design
The game features a **mechanical medieval aesthetic** combining:
- Stone castle architecture with brick patterns
- Rust and bronze colored mechanical elements
- Animated gears with rotating teeth
- Hanging chains with physics-based sag
- Flickering torches with glow effects
- Geometric character designs (triangular shapes for knights)

### Character Design
- **Player (Mechanical Knight)**
  - Stone grey armor with bronze helmet
  - Glowing yellow visor
  - Decorative gears on chest
  - Extendable blade weapon when attacking

- **Enemies (Mechanical Automatons)**
  - Rust-colored mechanical bodies
  - Glowing red eyes with torch-yellow centers
  - Central animated gear showing mechanical nature
  - Damaged automatons spark when low on health

### Level Design
- Multiple platforms at different heights
- Stone towers as vertical elements
- Open spaces for combat
- Decorative mechanical elements throughout
- Wide enough arena for enemy patrol patterns

## 🔧 Technical Details

### Built With
- **Pygame** - Game engine and rendering
- **Python 3** - Core programming language

### Game Architecture
- **Object-Oriented Design**: Separate classes for Player, Enemy, Level
- **Game Loop**: Standard game loop with event handling, update, and render phases
- **Physics**: Custom gravity and collision detection
- **Camera System**: Smooth scrolling camera that follows the player
- **State Management**: Clean separation of playing/won/lost game states

### Performance
- Runs at consistent 60 FPS
- Optimized collision detection
- Efficient rendering with camera culling
- Low memory footprint

## 🧪 Testing

Run the test suite to verify all game components:

```bash
cd game
python test_game.py
```

This will test:
- ✓ Module imports
- ✓ Player initialization and mechanics
- ✓ Enemy behavior and damage
- ✓ Level creation
- ✓ Game loop execution

## 📝 Acceptance Criteria Status

✅ Game runs without errors
✅ Player can move and jump
✅ At least 2 enemies present on screen (3 enemies implemented)
✅ Combat/defeat mechanic works
✅ Mechanical medieval visual theme is evident
✅ One complete playable level
✅ Game has win/lose states

## 🚀 Future Enhancements

Potential features for future versions:
- Multiple levels/rooms
- Power-ups and ability unlocks (true metroidvania style)
- More enemy types with varied behaviors
- Boss battles
- Collectibles and secrets
- Sound effects and music
- Particle effects for impacts
- More complex platforming challenges

## 🎓 Learning Resources

This game demonstrates:
- Pygame basics (surfaces, rects, events)
- Game loop architecture
- Sprite/entity management
- Collision detection
- State machines
- Camera systems
- Animation techniques

## 📄 License

This is a demonstration project created for educational purposes.

## 🙏 Credits

Created as a mini metroidvania game with mechanical medieval aesthetics using Pygame.

---

**Enjoy defending the mechanical fortress, brave knight!** ⚔️🏰⚙️
