# Pacman Game - Organized Version

A console-based Pacman game implemented in Python with organized, modular code structure.

## Overview

This is a refactored version of the original `oop.py` script, organized into clean, reusable functions for better maintainability and readability.

## Game Elements

- `@` - Pacman (the player)
- `G` - Ghosts (enemies)
- `P` - Pills (collectibles)
- `|` and `-` - Walls
- `.` - Empty spaces

## Controls

- `w` - Move up
- `s` - Move down
- `a` - Move left
- `d` - Move right

## Game Rules

- **Objective**: Collect pills while avoiding ghosts
- **Win Condition**: Collect pills until 2 or fewer remain
- **Lose Condition**: Touch a ghost
- **Movement**: Cannot move through walls

## Code Structure

### Core Functions

#### Game Initialization
- `initialize_game()` - Sets up the game map, UI elements, and color scheme

#### Rendering
- `render_board()` - Displays the game board with colored ASCII art

#### Ghost Movement
- `find_all_ghosts()` - Locates all ghost positions on the map
- `move_ghosts()` - Handles random ghost movement and collision detection
- `is_valid_position()` - Validates position boundaries

#### Player Movement
- `find_pacman()` - Locates Pacman's current position
- `get_next_pacman_position()` - Calculates next position based on input
- `move_pacman()` - Handles Pacman movement and collision detection

#### Game Logic
- `count_pills()` - Counts remaining pills on the map
- `check_win_condition()` - Determines if win condition is met
- `main()` - Main game loop coordinating all functions

### Function Return Values

The `move_pacman()` function returns two boolean values:
- `game_over` - True if Pacman hits a ghost
- `move_successful` - True if Pacman successfully moves to a new position

## Dependencies

- `random` - For ghost movement
- `termcolor` - For colored console output

## Running the Game

```bash
python oop_organized.py
```

## Improvements Over Original

- **Modular Design**: Code separated into logical functions
- **Reusability**: Functions can be easily tested and reused
- **Readability**: Clear function names and documentation
- **Maintainability**: Easier to modify and extend
- **Separation of Concerns**: Each function has a single responsibility
