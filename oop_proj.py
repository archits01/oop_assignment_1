import random
from termcolor import colored

def initialize_game():
    """Initialize the game map and UI elements."""
    game_map = [
        "|--------|",
        "|G..|..G.|",
        "|...PP...|",
        "|G....@|.|",
        "|...P..|.|",
        "|--------|"
    ]
    
    ui_elements = {
        'wall': [
            "......",
            "......",
            "......",
            "......"
        ],
        'ghost': [
            " .-.  ",
            "| OO| ",
            "|   | ",
            "'^^^' "
        ],
        'hero': [
            " .--. ",
            "/ _.-'",
            "\\  '-.",
            " '--' "
        ],
        'empty': [
            "      ",
            "      ",
            "      ",
            "      "
        ],
        'pill': [
            "      ",
            " .-.  ",
            " '-'  ",
            "      "
        ]
    }
    
    colors = {
        'wall': "blue",
        'ghost': "red",
        'pacman': "yellow",
        'pill': "grey"
    }
    
    return game_map, ui_elements, colors

#everything gets passed into this to render the game board
def render_board(game_map, ui_elements, colors, board_color=None):
    """Render the game board based on the positions in map."""
    for row in game_map:
        for piece in range(4):
            for point in row:
                color = board_color if board_color else colors.get('pacman' if point == '@' else 
                                                                  'ghost' if point == 'G' else
                                                                  'wall' if point in '|-' else
                                                                  'pill' if point == 'P' else None)
                
                if point == 'G':
                    print(colored(ui_elements['ghost'][piece], color or colors['ghost']), end='')
                elif point == '|' or point == '-':
                    print(colored(ui_elements['wall'][piece], color or colors['wall']), end='')
                elif point == '@':
                    print(colored(ui_elements['hero'][piece], color or colors['pacman']), end='')
                elif point == '.':
                    print(ui_elements['empty'][piece], end='')
                elif point == 'P':
                    print(colored(ui_elements['pill'][piece], color or colors['pill']), end='')
            print("", end='\n')


def find_all_ghosts(game_map):
    """Find all ghost positions on the map."""
    all_ghosts = []
    for x in range(len(game_map)):
        for y in range(len(game_map[x])):
            if game_map[x][y] == 'G':
                all_ghosts.append([x, y])
    return all_ghosts

def is_valid_position(x, y, game_map):
    """Check if a position is within valid bounds."""
    y_is_valid = y >= 0 and y < len(game_map[0])
    x_is_valid = x >= 0 and x < len(game_map)
    return x_is_valid and y_is_valid

def move_ghosts(game_map):
    """Move all ghosts randomly and return if game should end."""
    all_ghosts = find_all_ghosts(game_map)
    
    for ghost in all_ghosts:
        old_ghost_x = ghost[0]
        old_ghost_y = ghost[1]

        possible_directions = [
            [old_ghost_x, old_ghost_y + 1],  
            [old_ghost_x + 1, old_ghost_y],  
            [old_ghost_x, old_ghost_y - 1],  
            [old_ghost_x - 1, old_ghost_y]
        ]

        random_movement = random.randint(0, 2)
        next_ghost_x = possible_directions[random_movement][0]
        next_ghost_y = possible_directions[random_movement][1]

        if not is_valid_position(next_ghost_x, next_ghost_y, game_map):
            continue

        is_wall = game_map[next_ghost_x][next_ghost_y] in '|-'
        is_ghost = game_map[next_ghost_x][next_ghost_y] == 'G'
        is_pacman = game_map[next_ghost_x][next_ghost_y] == '@'

        if not is_wall and not is_ghost:
            if is_pacman:
                return True  # Game over
            else:
                game_map[old_ghost_x] = game_map[old_ghost_x][0:old_ghost_y] + "." + game_map[old_ghost_x][old_ghost_y + 1:]
                game_map[next_ghost_x] = game_map[next_ghost_x][0:next_ghost_y] + "G" + game_map[next_ghost_x][next_ghost_y + 1:]
    
    return False

def find_pacman(game_map):
    """Find Pacman's position on the map."""
    for x in range(len(game_map)):
        for y in range(len(game_map[x])):
            if game_map[x][y] == '@':
                return x, y
    return -1, -1

def get_next_pacman_position(pacman_x, pacman_y, key):
    """Calculate next Pacman position based on input key."""
    next_pacman_x = pacman_x
    next_pacman_y = pacman_y
    
    if key == 'a':
        next_pacman_y -= 1
    elif key == 's':
        next_pacman_x += 1
    elif key == 'w':
        next_pacman_x -= 1
    elif key == 'd':
        next_pacman_y += 1
    
    return next_pacman_x, next_pacman_y

def move_pacman(game_map, key):
    """Move Pacman based on user input and return game state."""
    pacman_x, pacman_y = find_pacman(game_map)
    next_pacman_x, next_pacman_y = get_next_pacman_position(pacman_x, pacman_y, key)
    
    if not is_valid_position(next_pacman_x, next_pacman_y, game_map):
        return False, False  # Invalid move
    
    is_wall = game_map[next_pacman_x][next_pacman_y] in '|-'
    if is_wall:
        return False, False  # Hit wall
    
    is_ghost = game_map[next_pacman_x][next_pacman_y] == 'G'
    if is_ghost:
        return True, False  # Game over, lost
    
    game_map[pacman_x] = game_map[pacman_x][0:pacman_y] + "." + game_map[pacman_x][pacman_y+1:]
    game_map[next_pacman_x] = game_map[next_pacman_x][0:next_pacman_y] + "@" + game_map[next_pacman_x][next_pacman_y + 1:]
    
    return False, True  # Successful move

def count_pills(game_map):
    """Count remaining pills on the map."""
    total_pills = 0
    for x in range(len(game_map)):
        for y in range(len(game_map[x])):
            if game_map[x][y] == 'P':
                total_pills += 1
    return total_pills

def check_win_condition(game_map):
    """Check if win condition is met (2 or fewer pills remaining)."""
    return count_pills(game_map) <= 2

def main():
    """Main game loop."""
    game_map, ui_elements, colors = initialize_game()
    game_finished = False
    win = False
    
    while not game_finished:
        render_board(game_map, ui_elements, colors)
        
        # Move ghosts
        ghost_caught_pacman = move_ghosts(game_map)
        if ghost_caught_pacman:
            game_finished = True
            win = False
            break
        
        # Get user input and move Pacman
        key = input()
        if key not in ['a', 's', 'w', 'd']:
            continue
            
        game_over, move_successful = move_pacman(game_map, key)
        if game_over:
            game_finished = True
            win = False
            break
        
        if not move_successful:
            continue
        
        # Check win condition
        if check_win_condition(game_map):
            win = True
            game_finished = True
            break
    
    # Render final board
    final_board_color = "green" if win else "red"
    render_board(game_map, ui_elements, colors, final_board_color)
    
    if win:
        print("You win! :)")
    else:
        print("You lost! :/")

if __name__ == "__main__":
    main()
