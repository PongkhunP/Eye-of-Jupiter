"""Main game logic and state management."""

import math
import random
import pygame
from constants import *
from player import Player
from entities import (
    create_game_map, get_tile_at, is_solid, create_movement_constraint,
    create_entities, Terminal
)
from puzzles import generate_puzzle, check_answer
from utils import distance, wrap_text, random_int, random_float


class Feedback:
    """Floating feedback text."""
    
    def __init__(self, text, color, x, y):
        self.text = text
        self.color = color
        self.x = x
        self.y = y
        self.time = FEEDBACK_DURATION
        self.max_time = FEEDBACK_DURATION


class LightningBolt:
    """Lightning bolt effect."""
    
    def __init__(self, x):
        self.x = x
        self.time = LIGHTNING_BOLT_LIFETIME
        self.max_time = LIGHTNING_BOLT_LIFETIME
        self.points = []
        self._generate_points()
    
    def _generate_points(self):
        """Generate random lightning path."""
        self.points = []
        y = 0
        x = self.x
        self.points.append((x, y))
        
        while y < SCREEN_HEIGHT:
            x += random_int(-20, 20)
            y += random_int(20, 50)
            self.points.append((x, y))


class Particle:
    """Particle effect."""
    
    def __init__(self, x, y, vx, vy, color):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.color = color
        self.time = PARTICLE_LIFETIME
        self.max_time = PARTICLE_LIFETIME


class GameState:
    """Main game state manager."""
    
    def __init__(self):
        # Game state
        self.state = STATE_WALK
        self.game_map = create_game_map()
        self.movement_constraint = create_movement_constraint(self.game_map)
        
        # Player
        self.player = Player(300, 280)
        
        # Entities
        self.entities = create_entities()
        self.solved_trials = 0
        
        # Game variables
        self.difficulty = 1
        self.streak = 0
        self.shake_time = 0
        self.storm_time = 0
        
        # Effects
        self.feedbacks = []
        self.lightning_bolts = []
        self.particles = []
        self.feedback_throttle = 0
        
        # Puzzle
        self.current_puzzle = None
        self.puzzle_input = ""
        self.puzzle_caller = None
        
        # Dialogue
        self.dialogue_speaker = ""
        self.dialogue_text = ""
        self.dialogue_color = COLOR_NPC_HERMES
        
        # Background
        self.bg_stars = []
        self._create_stars()
        
        # Input
        self.last_e_pressed = False
    
    def _create_stars(self):
        """Create background stars."""
        for _ in range(120):
            star = {
                'x': random.random() * SCREEN_WIDTH,
                'y': random.random() * SCREEN_HEIGHT,
                'radius': random.random() * 1.5 + 0.3,
                'speed': random.random() * 0.3 + 0.1,
            }
            self.bg_stars.append(star)
    
    def start_puzzle(self, entity):
        """Start a puzzle interaction."""
        self.puzzle_caller = entity
        puzzle_type = entity.puzzle_type if hasattr(entity, 'puzzle_type') else PUZZLE_MATH
        self.current_puzzle = generate_puzzle(puzzle_type, self.difficulty)
        self.puzzle_input = ""
        self.state = STATE_PUZZLE
    
    def submit_puzzle_answer(self, answer):
        """Process puzzle answer submission."""
        is_correct = check_answer(self.current_puzzle, answer)
        
        if is_correct:
            self.player.add_score(POINTS_PER_PUZZLE)
            self.streak += 1
            self.solved_trials += 1
            
            if self.streak >= 2:
                self.difficulty = min(self.difficulty + 1, DIFFICULTY_CAP)
                self.streak = 0
                self.add_feedback("Difficulty up! Storm intensifies", COLOR_SHRINE_PURPLE)
            
            self.add_feedback("+50 points! Trial solved!", COLOR_TERMINAL_GLOW)
            self.player.heal_o2(O2_REWARD)
            self.add_feedback("+15 O2", COLOR_HAZARD_BLUE)
            
            if self.puzzle_caller:
                self.puzzle_caller.done = True
                if hasattr(self.puzzle_caller, 'locked'):
                    self.puzzle_caller.locked = False
            
            if self.solved_trials >= 3:
                for entity in self.entities:
                    if isinstance(entity, Terminal):
                        entity.locked = False
            
            self.spawn_particles(self.player.x, self.player.y, COLOR_TERMINAL_GLOW)
        else:
            self.player.take_damage(1)
            self.streak = 0
            self.shake_time = SHAKE_DURATION
            self.add_feedback("Wrong! Zeus strikes! -1 HP", COLOR_TEXT_ERROR)
            self.spawn_lightning()
        
        self.state = STATE_WALK
        return is_correct
    
    def add_feedback(self, text, color):
        """Add floating feedback text."""
        feedback = Feedback(text, color, self.player.x + 13, self.player.y - 10)
        self.feedbacks.append(feedback)
    
    def add_feedback_throttled(self, text, color):
        """Add feedback with throttling."""
        self.feedback_throttle -= 1
        if self.feedback_throttle <= 0:
            self.add_feedback(text, color)
            self.feedback_throttle = FEEDBACK_THROTTLE
    
    def spawn_lightning(self):
        """Spawn lightning bolts."""
        for _ in range(3):
            bolt = LightningBolt(random_int(50, SCREEN_WIDTH - 50))
            self.lightning_bolts.append(bolt)
    
    def spawn_particles(self, x, y, color):
        """Spawn particle effects."""
        for _ in range(12):
            angle = random.random() * math.pi * 2
            speed = random_float(1, 4)
            particle = Particle(
                x, y,
                math.cos(angle) * speed,
                math.sin(angle) * speed,
                color
            )
            self.particles.append(particle)
    
    def update(self, dt, keys):
        """Update game state."""
        self.storm_time += dt * 0.8
        
        # Update background stars
        for star in self.bg_stars:
            star['y'] += star['speed'] * dt * 60 * 0.016
            if star['y'] > SCREEN_HEIGHT:
                star['y'] = 0
        
        if self.state == STATE_WALK:
            # Update player
            self.player.update(dt, keys, self.movement_constraint)
            
            # Check if player died from oxygen depletion
            if self.player.hp <= 0:
                self.state = STATE_LOSE
            
            # Check hazard damage
            for entity in self.entities:
                if entity.type == 'hazard' and entity.active:
                    entity.timer += dt
                    dist = distance(
                        self.player.x + 13, self.player.y + 15,
                        entity.x + 16, entity.y + 16
                    )
                    
                    if dist < HAZARD_RANGE and self.player.shield_time <= 0:
                        self.player.hp -= dt * HAZARD_DAMAGE_RATE
                        self.player.o2 -= dt * HAZARD_O2_DRAIN
                        self.add_feedback_throttled("Hazard! Taking damage!", COLOR_TEXT_ERROR)
                        
                        if self.player.hp <= 0:
                            self.state = STATE_LOSE
                
                # Update glow
                if hasattr(entity, 'glow_time'):
                    entity.glow_time += dt
            
            # Check E key for interactions
            e_now = keys.get('e') or keys.get('E')
            if e_now and not self.last_e_pressed:
                # Check entity interactions
                for entity in self.entities:
                    dist = distance(
                        self.player.x + 13, self.player.y + 15,
                        entity.x + entity.width / 2, entity.y + entity.height / 2
                    )
                    
                    if dist < 60:
                        if (entity.type == 'shrine' or entity.type == 'terminal') and not entity.done:
                            self.start_puzzle(entity)
                            break
                        elif entity.type == 'terminal' and not entity.locked:
                            self.state = STATE_WIN
                            break
                        elif entity.type == 'npc':
                            self.dialogue_speaker = entity.label
                            self.dialogue_text = entity.dialogue
                            self.dialogue_color = entity.color
                            self.state = STATE_DIALOGUE
                            break
            
            self.last_e_pressed = e_now
        
        elif self.state == STATE_PUZZLE:
            if self.current_puzzle:
                self.current_puzzle.timer -= dt
                if self.current_puzzle.timer <= 0:
                    self.player.take_damage(1)
                    self.shake_time = SHAKE_DURATION
                    self.add_feedback("Time's up! Zeus's wrath!", COLOR_TEXT_ERROR)
                    self.spawn_lightning()
                    self.state = STATE_WALK
                    
                    if self.player.hp <= 0:
                        self.state = STATE_LOSE
        
        elif self.state == STATE_DIALOGUE:
            e_now = keys.get('e') or keys.get('E')
            if e_now and not self.last_e_pressed:
                self.state = STATE_WALK
            self.last_e_pressed = e_now
        
        else:
            self.last_e_pressed = keys.get('e') or keys.get('E')
        
        # Update effects
        self.feedbacks = [f for f in self.feedbacks if f.time > 0]
        for feedback in self.feedbacks:
            feedback.time -= 1
            feedback.y -= 0.35
        
        self.lightning_bolts = [b for b in self.lightning_bolts if b.time > 0]
        for bolt in self.lightning_bolts:
            bolt.time -= 1
        
        self.particles = [p for p in self.particles if p.time > 0]
        for particle in self.particles:
            particle.time -= 1
            particle.x += particle.vx * 0.9
            particle.y += particle.vy * 0.9
        
        if self.shake_time > 0:
            self.shake_time -= 1
    
    def is_alive(self):
        """Check if player is still alive."""
        return self.player.hp > 0
