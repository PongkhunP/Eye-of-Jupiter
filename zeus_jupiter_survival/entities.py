"""Game entities (NPCs, shrines, hazards, etc.)."""

import math
import random
from constants import *


class Entity:
    """Base class for all entities."""
    
    def __init__(self, entity_type, x, y, width, height):
        self.type = entity_type
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.glow_time = 0
    
    def get_center(self):
        """Return entity center coordinates."""
        return self.x + self.width / 2, self.y + self.height / 2


class Shrine(Entity):
    """A puzzle shrine entity."""
    
    def __init__(self, x, y, label, color, puzzle_type):
        super().__init__('shrine', x, y, 36, 36)
        self.label = label
        self.color = color
        self.puzzle_type = puzzle_type
        self.done = False
    
    def is_completed(self):
        """Check if shrine puzzle is completed."""
        return self.done


class Terminal(Entity):
    """The escape pod terminal."""
    
    def __init__(self, x, y):
        super().__init__('terminal', x, y, 72, 32)
        self.label = 'Escape Pod'
        self.color = COLOR_TERMINAL
        self.puzzle_type = PUZZLE_MATH
        self.locked = True
        self.done = False
    
    def unlock(self):
        """Unlock the terminal."""
        self.locked = False


class Hazard(Entity):
    """A hazard entity (lightning, acid rain, etc.)."""
    
    def __init__(self, x, y, label, color):
        super().__init__('hazard', x, y, 32, 32)
        self.label = label
        self.color = color
        self.active = True
        self.timer = 0
    
    def get_damage(self):
        """Get current damage rate."""
        if not self.active:
            return 0
        return HAZARD_DAMAGE_RATE


class NPC(Entity):
    """Non-player character."""
    
    def __init__(self, x, y, label, color, dialogue):
        super().__init__('npc', x, y, 28, 34)
        self.label = label
        self.color = color
        self.dialogue = dialogue


def create_game_map():
    """Create the game map."""
    G = TILE_GRASS
    R = TILE_LAVA
    W = TILE_WALL
    C = TILE_CRYSTAL
    L = TILE_LEAF
    
    game_map = [
        [W, W, W, W, W, W, W, W, W, W, W, W, W, W, W],
        [W, G, G, G, G, G, R, R, R, G, G, G, G, G, W],
        [W, G, C, C, G, G, R, R, R, G, G, C, C, G, W],
        [W, G, C, C, G, G, R, R, R, G, G, C, C, G, W],
        [W, G, G, G, G, G, R, R, R, G, G, G, G, G, W],
        [W, G, G, G, G, G, R, R, R, G, G, G, G, G, W],
        [W, R, R, R, R, R, R, R, R, R, R, R, R, R, W],
        [W, R, R, R, R, R, R, R, R, R, R, R, R, R, W],
        [W, G, G, G, L, G, G, G, G, G, L, G, G, G, W],
        [W, G, G, G, G, G, G, G, G, G, G, G, G, G, W],
        [W, W, W, W, W, W, W, W, W, W, W, W, W, W, W],
    ]
    
    return game_map


def get_tile_at(game_map, px, py):
    """Get tile type at pixel position."""
    tx = int(px / TILE_SIZE)
    ty = int(py / TILE_SIZE)
    
    if tx < 0 or tx >= MAP_WIDTH or ty < 0 or ty >= MAP_HEIGHT:
        return TILE_WALL
    
    return game_map[ty][tx]


def is_solid(game_map, px, py):
    """Check if position is solid (wall or crystal)."""
    tile = get_tile_at(game_map, px, py)
    return tile == TILE_WALL or tile == TILE_CRYSTAL


def create_movement_constraint(game_map):
    """Create a movement constraint function for the player."""
    def constraint(current_x, current_y, new_x, new_y, width, height):
        # Check corners with adjusted size
        pw = width - 4
        ph = height - 4
        
        # X-axis
        if not (is_solid(game_map, new_x, current_y) or
                is_solid(game_map, new_x + pw, current_y) or
                is_solid(game_map, new_x, current_y + ph) or
                is_solid(game_map, new_x + pw, current_y + ph)):
            current_x = new_x
        
        # Y-axis
        if not (is_solid(game_map, current_x, new_y) or
                is_solid(game_map, current_x + pw, new_y) or
                is_solid(game_map, current_x + pw, new_y + ph) or
                is_solid(game_map, current_x, new_y + ph)):
            current_y = new_y
        
        return current_x, current_y
    
    return constraint


def create_entities():
    """Create all game entities."""
    entities = [
        Shrine(88, 88, 'Shrine of Zeus', COLOR_SHRINE_GOLD, PUZZLE_SEQUENCE),
        Shrine(484, 88, 'Oracle of Hera', COLOR_SHRINE_PURPLE, PUZZLE_RIDDLE),
        Hazard(160, 380, 'Lightning Storm', COLOR_HAZARD_BLUE),
        Hazard(440, 380, 'Acid Rain', COLOR_HAZARD_GREEN),
        Terminal(290, 44),
        NPC(120, 340, 'Hermes', COLOR_NPC_HERMES,
            "Mortal! Zeus is furious you landed on his domain. Solve the trials to earn safe passage. Beware the storms — they drain your oxygen!"),
        NPC(500, 340, 'Poseidon', COLOR_NPC_POSEIDON,
            "The storms of Jupiter are Zeus's breath itself. Answer 3 trials and he may spare you. Fail... and you become part of the atmosphere."),
    ]
    
    return entities
