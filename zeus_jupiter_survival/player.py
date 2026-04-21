"""Player class."""

from constants import *


class Player:
    """The main player character."""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 26
        self.height = 30
        self.speed = PLAYER_SPEED
        
        self.hp = PLAYER_MAX_HP
        self.max_hp = PLAYER_MAX_HP
        self.o2 = PLAYER_MAX_O2
        self.score = 0
        
        self.anim_time = 0
        self.direction = 0
        self.shield_time = 0
    
    def update(self, dt, keys, movement_constraint):
        """Update player state."""
        # Handle movement
        mx, my = 0, 0
        
        if keys.get('w') or keys.get('W') or keys.get('up'):
            my = -1
        if keys.get('s') or keys.get('S') or keys.get('down'):
            my = 1
        if keys.get('a') or keys.get('A') or keys.get('left'):
            mx = -1
        if keys.get('d') or keys.get('D') or keys.get('right'):
            mx = 1
        
        # Normalize diagonal movement
        if mx != 0 and my != 0:
            mx *= 0.707
            my *= 0.707
        
        # Calculate new position
        new_x = self.x + mx * self.speed
        new_y = self.y + my * self.speed
        
        # Apply movement constraint
        if movement_constraint:
            self.x, self.y = movement_constraint(self.x, self.y, new_x, new_y, self.width, self.height)
        else:
            self.x = new_x
            self.y = new_y
        
        # Clamp to screen
        self.x = max(4, min(SCREEN_WIDTH - self.width - 4, self.x))
        self.y = max(34, min(SCREEN_HEIGHT - self.height - 4, self.y))
        
        # Update animation and shield
        if mx != 0 or my != 0:
            self.anim_time += dt * 60
        
        if self.shield_time > 0:
            self.shield_time -= dt
        
        # O2 drain
        self.o2 -= dt * O2_DRAIN_RATE
        if self.o2 <= 0:
            self.o2 = 0
            self.hp -= dt * O2_DAMAGE_RATE
    
    def get_center(self):
        """Return player center coordinates."""
        return self.x + self.width // 2, self.y + self.height // 2
    
    def take_damage(self, amount):
        """Apply damage to player."""
        self.hp -= amount
        if self.hp < 0:
            self.hp = 0
    
    def heal_o2(self, amount):
        """Restore oxygen."""
        self.o2 = min(PLAYER_MAX_O2, self.o2 + amount)
    
    def add_score(self, amount):
        """Add to score."""
        self.score += amount
    
    def activate_shield(self, duration=3.0):
        """Activate shield for specified duration."""
        self.shield_time = duration
    
    def is_alive(self):
        """Check if player is still alive."""
        return self.hp > 0
