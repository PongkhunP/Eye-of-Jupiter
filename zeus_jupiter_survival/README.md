# Zeus Jupiter Survival

A pygame adaptation of the HTML-based puzzle game. Escape from Jupiter by solving trials while managing oxygen and avoiding hazards!

## Overview

You've crashed on Jupiter and must escape by solving three puzzle trials across different shrine temples. Navigate the dangerous terrain, interact with NPCs for guidance, and reach the escape pod before your oxygen runs out or the storms consume you!

## Game Features

- **2D Top-down Navigation**: Use WASD or arrow keys to explore the map
- **Multiple Puzzle Types**:
  - Math puzzles (arithmetic problems)
  - Sequence completion (find the pattern)
  - Riddles (answer Zeus's mystical questions)
  - Pattern recognition

- **Dynamic Difficulty**: Difficulty increases as you solve more puzzles
- **Resource Management**:
  - Health Points (HP): Lose HP from wrong answers and hazards
  - Oxygen (O2): Depletes over time, recovers when solving puzzles

- **Interactive NPCs**: Talk to Hermes and Poseidon for hints
- **Hazards**: Lightning storms and acid rain that damage you
- **Score System**: Earn points for solving puzzles

## Installation

### Requirements
- Python 3.7+
- pygame 2.1.0+

### Setup

1. Navigate to the project directory:
```bash
cd zeus_jupiter_survival
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Game

```bash
python main.py
```

## Controls

| Key | Action |
|-----|--------|
| **W / Arrow Up** | Move up |
| **A / Arrow Left** | Move left |
| **S / Arrow Down** | Move down |
| **D / Arrow Right** | Move right |
| **E** | Interact with entities (shrines, NPCs, terminal) |
| **Enter** | Submit puzzle answer |
| **Backspace** | Delete character when typing answer |

## Game States

### Walk State
- Explore the map, interact with entities
- Watch your O2 and HP

### Puzzle State
- Answer questions before time runs out
- Type your answer and press Enter
- Correct answers: +50 points, +15 O2, advance difficulty
- Wrong answers: -1 HP, reset streak

### Dialogue State
- Read messages from NPCs
- Press E to close and continue

### Win State
- Successfully reach the escape pod after solving 3 trials
- See your final score

### Lose State
- Game over when HP reaches 0 or O2 depletes
- Restart by running the game again

## Project Structure

```
zeus_jupiter_survival/
├── main.py              # Game entry point and main loop
├── game.py              # Game state and logic
├── player.py            # Player class and mechanics
├── entities.py          # NPCs, hazards, shrines, terminals
├── puzzles.py           # Puzzle generation and checking
├── renderer.py          # All rendering/graphics code
├── constants.py         # Game constants and colors
├── utils.py             # Utility functions
├── requirements.txt     # Python dependencies
├── README.md            # This file
└── assets/              # For future sprites/sounds
```

## Game Mechanics

### Solving Puzzles
1. Walk up to a shrine, hazard terminal, or escape pod
2. Press E to interact
3. A puzzle appears with time limit
4. Type your answer and press Enter
5. Correct answer = progress towards escape + rewards
6. Wrong answer = HP loss + time penalty

### Oxygen Management
- O2 starts at 100 and drains 1.2 per second
- Hazards drain additional O2 (2.0 per second in range)
- Solving puzzles restores 15 O2
- When O2 reaches 0, you take damage instead

### Difficulty System
- Starts at Level 1
- Increases by 1 each time you solve 2 puzzles in a row
- Max difficulty is 6
- Affects puzzle complexity and time limit

### Health System
- Start with 5 HP
- Each wrong answer: -1 HP
- Hazard contact: -0.6 HP per second
- O2 depletion: -0.8 HP per second
- Game over when HP reaches 0

## Development Notes

- The game is built with a modular architecture
- Each component (player, entities, puzzles) is independent
- Rendering is separated from logic
- Easy to extend with new puzzle types or entities

## License

Original HTML game concept. Pygame adaptation.

## Future Enhancements

- Sound effects and background music
- Sprite-based graphics
- Additional puzzle types
- Multiplayer modes
- Persistent high scores
- Level editor
