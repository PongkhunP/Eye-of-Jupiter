"""Game rendering."""

import math
import pygame
from constants import *
from utils import wrap_text, random_int


class GameRenderer:
    """Handles all game rendering."""
    
    def __init__(self, screen):
        self.screen = screen
        self.font_large = pygame.font.Font(None, 38)
        self.font_big = pygame.font.Font(None, 24)
        self.font_normal = pygame.font.Font(None, 18)
        self.font_small = pygame.font.Font(None, 14)
        self.font_tiny = pygame.font.Font(None, 11)
        
        # Use monospace font
        try:
            self.font_mono_large = pygame.font.Font(None, 38)
            self.font_mono_big = pygame.font.Font(None, 24)
            self.font_mono_normal = pygame.font.Font(None, 18)
            self.font_mono_small = pygame.font.Font(None, 14)
            self.font_mono_tiny = pygame.font.Font(None, 11)
        except:
            self.font_mono_large = self.font_large
            self.font_mono_big = self.font_big
            self.font_mono_normal = self.font_normal
            self.font_mono_small = self.font_small
            self.font_mono_tiny = self.font_tiny
    
    def draw_tile(self, x, y, tile_type):
        """Draw a single tile."""
        rect = pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)
        
        if tile_type == TILE_GRASS:
            # Checkerboard pattern
            checker = (int(x / TILE_SIZE) + int(y / TILE_SIZE)) % 2
            color = COLOR_GRASS_1 if checker == 0 else COLOR_GRASS_2
            pygame.draw.rect(self.screen, color, rect)
        
        elif tile_type == TILE_LAVA:
            pygame.draw.rect(self.screen, COLOR_LAVA, rect)
            pygame.draw.rect(self.screen, COLOR_LAVA_BORDER, rect, 1)
        
        elif tile_type == TILE_WALL:
            pygame.draw.rect(self.screen, COLOR_WALL, rect)
            inner_rect = pygame.Rect(x + 2, y + 2, TILE_SIZE - 4, TILE_SIZE - 4)
            pygame.draw.rect(self.screen, COLOR_WALL_INNER, inner_rect)
        
        elif tile_type == TILE_CRYSTAL:
            pygame.draw.rect(self.screen, (26, 10, 42), rect)
        
        elif tile_type == TILE_LEAF:
            pygame.draw.rect(self.screen, COLOR_LEAF, rect)
    
    def draw_map(self, game_map):
        """Draw the entire map."""
        for ty in range(len(game_map)):
            for tx in range(len(game_map[ty])):
                self.draw_tile(tx * TILE_SIZE, ty * TILE_SIZE, game_map[ty][tx])
    
    def draw_storm_clouds(self, storm_time):
        """Draw animated storm clouds."""
        t = storm_time
        for i in range(5):
            cx = ((i * 160 + t * 18) % 720) - 60
            cy = 30 + math.sin(t * 0.5 + i) * 15
            
            alpha_surf = pygame.Surface((1, 1), pygame.SRCALPHA)
            alpha_surf.fill((*COLOR_PUZZLE_BORDER, int(0.18 * 255)))
            
            color = COLOR_PUZZLE_BORDER if i % 2 == 0 else (123, 47, 190)
            
            # Draw ellipses
            pygame.draw.ellipse(self.screen, (*color, int(0.18 * 255)), 
                              pygame.Rect(cx - 90, cy - 35, 180, 70))
            pygame.draw.ellipse(self.screen, (*color, int(0.18 * 255)),
                              pygame.Rect(cx + 50 - 70, cy + 10 - 28, 140, 56))
    
    def draw_lightning_bolts(self, lightning_bolts):
        """Draw lightning bolts."""
        for bolt in lightning_bolts:
            alpha = int((bolt.time / bolt.max_time) * 255)
            
            # Draw lightning with white lines
            for i in range(len(bolt.points) - 1):
                x1, y1 = bolt.points[i]
                x2, y2 = bolt.points[i + 1]
                pygame.draw.line(self.screen, COLOR_LIGHTNING, (x1, y1), (x2, y2), 2)
    
    def draw_entity(self, entity, storm_time, solved_trials=0):
        """Draw a single entity."""
        if entity.type == 'shrine':
            self._draw_shrine(entity, storm_time)
        elif entity.type == 'terminal':
            self._draw_terminal(entity, storm_time, solved_trials)
        elif entity.type == 'hazard':
            self._draw_hazard(entity, storm_time)
        elif entity.type == 'npc':
            self._draw_npc(entity, storm_time)
    
    def _draw_shrine(self, shrine, storm_time):
        """Draw a shrine entity."""
        glow = 0.5 + 0.5 * math.sin(shrine.glow_time * 3)
        
        # Draw main circle
        color = (42, 42, 42) if shrine.done else shrine.color
        pygame.draw.circle(self.screen, color, (int(shrine.x + 18), int(shrine.y + 18)), 18)
        
        # Draw glow if not done
        if not shrine.done:
            glow_surface = pygame.Surface((52, 52), pygame.SRCALPHA)
            pygame.draw.circle(glow_surface, (*shrine.color, int((0.3 + 0.3 * glow) * 255)), 
                             (26, 26), 26)
            self.screen.blit(glow_surface, (int(shrine.x - 8), int(shrine.y - 8)))
        
        # Draw icon
        icon_color = (85, 85, 85) if shrine.done else (255, 255, 255)
        icon_text = self.font_mono_big.render('✓' if shrine.done else '⚡', True, icon_color)
        icon_rect = icon_text.get_rect(center=(int(shrine.x + 18), int(shrine.y + 24)))
        self.screen.blit(icon_text, icon_rect)
        
        # Draw label
        label_text = self.font_mono_tiny.render(shrine.label, True, (0, 0, 0))
        label_rect = label_text.get_rect(center=(int(shrine.x + 18), int(shrine.y + 42)))
        self.screen.blit(label_text, label_rect)
    
    def _draw_terminal(self, terminal, storm_time, solved_trials=0):
        """Draw the escape pod terminal."""
        color = COLOR_TERMINAL_LOCKED if terminal.locked else COLOR_TERMINAL
        pygame.draw.rect(self.screen, color, 
                        (int(terminal.x), int(terminal.y), terminal.width, terminal.height))
        
        border_color = COLOR_TERMINAL_GLOW if terminal.locked else (159, 225, 203)
        pygame.draw.rect(self.screen, border_color,
                        (int(terminal.x), int(terminal.y), terminal.width, terminal.height), 2)
        
        # Draw glow if unlocked
        if not terminal.locked:
            glow = 0.5 + 0.5 * math.sin(terminal.glow_time * 3)
            glow_surface = pygame.Surface((terminal.width + 8, terminal.height + 8), pygame.SRCALPHA)
            pygame.draw.rect(glow_surface, (*COLOR_TERMINAL_GLOW, int((0.3 + 0.3 * glow) * 255)),
                           (0, 0, terminal.width + 8, terminal.height + 8))
            self.screen.blit(glow_surface, (int(terminal.x - 4), int(terminal.y - 4)))
        
        # Draw text
        text_color = COLOR_TERMINAL_GLOW if terminal.locked else (255, 255, 255)
        text = self.font_mono_small.render('LOCKED' if terminal.locked else 'LAUNCH', True, text_color)
        text_rect = text.get_rect(center=(int(terminal.x + terminal.width / 2), 
                                          int(terminal.y + 14)))
        self.screen.blit(text, text_rect)
        
        sub_text_color = (159, 225, 203)
        sub_text = self.font_mono_tiny.render(
            f'Solve {3 - solved_trials} more' if terminal.locked else 'Press E!',
            True, sub_text_color
        )
        sub_rect = sub_text.get_rect(center=(int(terminal.x + terminal.width / 2),
                                            int(terminal.y + 26)))
        self.screen.blit(sub_text, sub_rect)
    
    def _draw_hazard(self, hazard, storm_time):
        """Draw a hazard entity."""
        pulse = 0.5 + 0.5 * math.sin(storm_time * 4 + hazard.x)
        
        # Draw pulsing outer circle
        radius = int(20 + pulse * 8)
        pygame.draw.circle(self.screen, hazard.color,
                         (int(hazard.x + 16), int(hazard.y + 16)), radius)
        
        # Draw inner circle
        pygame.draw.circle(self.screen, hazard.color,
                         (int(hazard.x + 16), int(hazard.y + 16)), 14)
        
        # Draw icon
        icon_text = self.font_mono_normal.render(
            '⚡' if 'Lightning' in hazard.label else '☁',
            True, (255, 255, 255)
        )
        icon_rect = icon_text.get_rect(center=(int(hazard.x + 16), int(hazard.y + 20)))
        self.screen.blit(icon_text, icon_rect)
    
    def _draw_npc(self, npc, storm_time):
        """Draw an NPC entity."""
        bob = math.sin(storm_time * 2 + npc.x) * 3
        
        # Draw body
        pygame.draw.rect(self.screen, npc.color,
                        (int(npc.x), int(npc.y + 14 + bob), npc.width, npc.height - 14))
        
        # Draw head
        pygame.draw.circle(self.screen, (255, 218, 185),
                         (int(npc.x + 14), int(npc.y + 12 + bob)), 11)
        
        # Draw hat/crown
        hat_points = [
            (int(npc.x), int(npc.y + 14 + bob)),
            (int(npc.x + 28), int(npc.y + 14 + bob)),
            (int(npc.x + 14), int(npc.y - 2 + bob)),
        ]
        pygame.draw.polygon(self.screen, npc.color, hat_points)
        
        # Draw label
        label_text = self.font_mono_small.render(npc.label, True, (255, 255, 255))
        label_rect = label_text.get_rect(center=(int(npc.x + 14), int(npc.y + 40 + bob)))
        self.screen.blit(label_text, label_rect)
        
        # Draw exclamation mark
        exclaim_text = self.font_mono_normal.render('!', True, COLOR_NPC_HERMES)
        exclaim_rect = exclaim_text.get_rect(center=(int(npc.x + 14), int(npc.y - 8 + bob)))
        self.screen.blit(exclaim_text, exclaim_rect)
    
    def draw_player(self, player):
        """Draw the player character."""
        bob = math.sin(player.anim_time * 0.12) * 2
        px = int(player.x)
        py = int(player.y + bob)
        
        # Draw body
        pygame.draw.rect(self.screen, COLOR_PLAYER, (px + 2, py + 4, 22, 24))
        
        # Draw limbs
        pygame.draw.rect(self.screen, COLOR_PLAYER_DARK, (px - 2, py + 6, 6, 20))
        pygame.draw.rect(self.screen, COLOR_PLAYER_DARK, (px + 20, py + 6, 6, 20))
        pygame.draw.rect(self.screen, COLOR_PLAYER_DARK, (px + 6, py + 26, 6, 16))
        pygame.draw.rect(self.screen, COLOR_PLAYER_DARK, (px + 14, py + 26, 6, 16))
        
        # Draw helmet
        pygame.draw.rect(self.screen, COLOR_HELMET, (px + 4, py + 2, 18, 6))
        pygame.draw.rect(self.screen, COLOR_HELMET_LIGHT, (px + 5, py + 3, 16, 4))
        
        # Draw shield if active
        if player.shield_time > 0:
            shield_surface = pygame.Surface((40, 40), pygame.SRCALPHA)
            pygame.draw.circle(shield_surface, (*COLOR_HELMET, int(0.4 * 255)), (20, 20), 20)
            self.screen.blit(shield_surface, (px - 7, py - 6))
        
        # Draw eyes
        pygame.draw.rect(self.screen, (150, 200, 255), (px + 1, py + 8, 4, 3))
        pygame.draw.rect(self.screen, (150, 200, 255), (px + 21, py + 8, 4, 3))
    
    def draw_hud(self, player, solved_trials, difficulty):
        """Draw the heads-up display."""
        # Background
        hud_bg = pygame.Surface((SCREEN_WIDTH, 32), pygame.SRCALPHA)
        hud_bg.fill(COLOR_HUD_BG_ALPHA)
        self.screen.blit(hud_bg, (0, 0))
        
        # Hearts
        for i in range(player.max_hp):
            color = (226, 75, 74) if i < int(math.ceil(player.hp)) else (51, 51, 51)
            heart_text = self.font_mono_normal.render('♥', True, color)
            self.screen.blit(heart_text, (8 + i * 22, 10))
        
        # O2 Bar
        o2_color = COLOR_O2_NORMAL
        if player.o2 <= 50:
            o2_color = COLOR_O2_LOW
        if player.o2 <= 25:
            o2_color = COLOR_O2_CRITICAL
        
        # Background bar
        pygame.draw.rect(self.screen, (85, 85, 85), (125, 10, 120, 12))
        # O2 fill
        fill_width = int(120 * (player.o2 / 100))
        pygame.draw.rect(self.screen, o2_color, (125, 10, fill_width, 12))
        
        # O2 label
        o2_text = self.font_mono_tiny.render('O2', True, (204, 204, 204))
        self.screen.blit(o2_text, (128, 12))
        
        # Score
        score_text = self.font_mono_small.render(f'Score: {player.score}', True, COLOR_NPC_HERMES)
        self.screen.blit(score_text, (260, 12))
        
        # Trials
        trials_text = self.font_mono_small.render(f'Trials: {solved_trials}/3', True, COLOR_TERMINAL_GLOW)
        self.screen.blit(trials_text, (400, 12))
        
        # Difficulty
        diff_text = self.font_mono_small.render(f'Lv {difficulty}', True, (175, 169, 236))
        self.screen.blit(diff_text, (580, 12))
    
    def draw_puzzle_overlay(self, puzzle, solved_trials):
        """Draw the puzzle overlay."""
        # Background overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 10, 209))
        self.screen.blit(overlay, (0, 0))
        
        # Puzzle box
        cx, cy = SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2
        box_rect = pygame.Rect(cx - 200, cy - 160, 400, 300)
        pygame.draw.rect(self.screen, COLOR_PUZZLE_BG, box_rect)
        pygame.draw.rect(self.screen, COLOR_PUZZLE_BORDER, box_rect, 2)
        
        # Draw caller icon if available
        pygame.draw.circle(self.screen, COLOR_HAZARD_BLUE, (int(cx), int(cy - 110)), 22)
        icon_text = self.font_mono_normal.render('⚡', True, (255, 255, 255))
        icon_rect = icon_text.get_rect(center=(int(cx), int(cy - 104)))
        self.screen.blit(icon_text, icon_rect)
        
        # Type label
        type_label = {
            'math': "Math Trial",
            'sequence': "Sequence Trial",
            'riddle': "Zeus's Riddle",
            'pattern': "Pattern Trial"
        }.get(puzzle.type, "Trial")
        
        type_text = self.font_mono_tiny.render(type_label, True, (204, 204, 204))
        type_rect = type_text.get_rect(center=(int(cx), int(cy - 80)))
        self.screen.blit(type_text, type_rect)
        
        # Question
        lines = puzzle.question.split('\n')
        for i, line in enumerate(lines):
            q_text = self.font_mono_normal.render(line, True, (255, 255, 255))
            q_rect = q_text.get_rect(center=(int(cx), int(cy - 52 + i * 24)))
            self.screen.blit(q_text, q_rect)
        
        # Hint
        if puzzle.hint:
            hint_text = self.font_mono_tiny.render(f"Hint: {puzzle.hint}", True, (136, 136, 136))
            hint_rect = hint_text.get_rect(center=(int(cx), int(cy + 10)))
            self.screen.blit(hint_text, hint_rect)
        
        # Timer bar
        timer_ratio = max(0, puzzle.timer / puzzle.timer_max)
        if timer_ratio > 0.5:
            bar_color = COLOR_TERMINAL
        elif timer_ratio > 0.25:
            bar_color = COLOR_O2_LOW
        else:
            bar_color = COLOR_TEXT_ERROR
        
        pygame.draw.rect(self.screen, (26, 42, 58), (cx - 150, cy + 28, 300, 10))
        pygame.draw.rect(self.screen, bar_color, (cx - 150, cy + 28, int(300 * timer_ratio), 10))
        
        # Timer text
        timer_text = self.font_mono_small.render(f"Time: {max(0, int(puzzle.timer))}s", True, (170, 170, 170))
        timer_rect = timer_text.get_rect(center=(int(cx), int(cy + 55)))
        self.screen.blit(timer_text, timer_rect)
        
        # Instructions
        instr_text = self.font_mono_tiny.render("Type below and press Enter or Confirm", True, (102, 102, 102))
        instr_rect = instr_text.get_rect(center=(int(cx), int(cy + 75)))
        self.screen.blit(instr_text, instr_rect)
    
    def draw_dialogue(self, speaker, text, color):
        """Draw dialogue box."""
        # Background
        pygame.draw.rect(self.screen, (0, 0, 20), (0, SCREEN_HEIGHT - 115, SCREEN_WIDTH, 115))
        
        # Dialogue box
        box_rect = pygame.Rect(8, SCREEN_HEIGHT - 108, SCREEN_WIDTH - 16, 102)
        pygame.draw.rect(self.screen, COLOR_PUZZLE_BG, box_rect)
        pygame.draw.rect(self.screen, color, box_rect, 2)
        
        # Speaker name
        speaker_text = self.font_mono_small.render(speaker, True, color)
        self.screen.blit(speaker_text, (22, SCREEN_HEIGHT - 89))
        
        # Dialogue text (wrapped)
        y_pos = SCREEN_HEIGHT - 70
        words = text.split()
        line = ""
        for word in words:
            test_line = line + word + " "
            if self.font_mono_small.size(test_line)[0] > SCREEN_WIDTH - 44 and line:
                word_text = self.font_mono_small.render(line, True, (255, 255, 255))
                self.screen.blit(word_text, (22, y_pos))
                y_pos += 20
                line = word + " "
            else:
                line = test_line
        
        if line:
            word_text = self.font_mono_small.render(line, True, (255, 255, 255))
            self.screen.blit(word_text, (22, y_pos))
        
        # Close instruction
        close_text = self.font_mono_tiny.render('Press E to close', True, (85, 85, 85))
        close_rect = close_text.get_rect(right=SCREEN_WIDTH - 18, bottom=SCREEN_HEIGHT - 8)
        self.screen.blit(close_text, close_rect)
    
    def draw_win_screen(self, player, solved_trials):
        """Draw win screen."""
        pygame.draw.rect(self.screen, (0, 0, 10), (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        
        # Title
        title_text = self.font_mono_large.render('ESCAPED!', True, COLOR_TERMINAL_GLOW)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 60))
        self.screen.blit(title_text, title_rect)
        
        # Subtitle
        sub_text = self.font_mono_normal.render('You survived Jupiter!', True, COLOR_NPC_HERMES)
        sub_rect = sub_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20))
        self.screen.blit(sub_text, sub_rect)
        
        # Message
        msg_text = self.font_mono_small.render('Zeus grants you safe passage, mortal.', True, COLOR_HAZARD_BLUE)
        msg_rect = msg_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        self.screen.blit(msg_text, msg_rect)
        
        # Stats
        stats_text = self.font_mono_small.render(
            f'Score: {player.score}   Trials solved: {solved_trials}',
            True, (159, 225, 203)
        )
        stats_rect = stats_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
        self.screen.blit(stats_text, stats_rect)
        
        # Instructions
        instr_text = self.font_mono_small.render('Refresh to play again', True, (85, 85, 85))
        instr_rect = instr_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100))
        self.screen.blit(instr_text, instr_rect)
    
    def draw_lose_screen(self):
        """Draw lose screen."""
        pygame.draw.rect(self.screen, (0, 0, 10), (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        
        # Title
        title_text = self.font_mono_large.render('CONSUMED', True, COLOR_TEXT_ERROR)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 60))
        self.screen.blit(title_text, title_rect)
        
        # Subtitle
        sub_text = self.font_mono_normal.render("You became part of Jupiter's storms.", True, (240, 149, 149))
        sub_rect = sub_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20))
        self.screen.blit(sub_text, sub_rect)
        
        # Message
        msg_text = self.font_mono_small.render('Zeus wins this time.', True, (136, 136, 136))
        msg_rect = msg_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        self.screen.blit(msg_text, msg_rect)
        
        # Instructions
        instr_text = self.font_mono_small.render('Refresh to try again', True, (85, 85, 85))
        instr_rect = instr_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
        self.screen.blit(instr_text, instr_rect)
    
    def draw_particles(self, particles):
        """Draw particle effects."""
        for particle in particles:
            alpha = int((particle.time / particle.max_time) * 255)
            color = (*particle.color, alpha)
            pygame.draw.circle(self.screen, particle.color,
                             (int(particle.x), int(particle.y)), 3)
    
    def draw_answer_input(self, puzzle_input, puzzle_type):
        """Draw the answer input UI at the bottom of the screen."""
        # Input field background
        input_height = 45
        input_y = SCREEN_HEIGHT - input_height - 8
        
        # Background panel
        bg_rect = pygame.Rect(8, input_y, SCREEN_WIDTH - 16, input_height)
        pygame.draw.rect(self.screen, COLOR_PUZZLE_BG, bg_rect)
        pygame.draw.rect(self.screen, COLOR_PUZZLE_BORDER, bg_rect, 2)
        
        # Input field box
        field_width = SCREEN_WIDTH - 120
        field_height = 32
        field_x = 16
        field_y = input_y + 6
        
        field_rect = pygame.Rect(field_x, field_y, field_width, field_height)
        pygame.draw.rect(self.screen, (10, 20, 35), field_rect)
        pygame.draw.rect(self.screen, COLOR_HAZARD_BLUE, field_rect, 2)
        
        # Input text
        placeholder = ""
        if puzzle_type == "riddle":
            placeholder = "One word answer..." if not puzzle_input else puzzle_input
        else:
            placeholder = "Your answer..." if not puzzle_input else puzzle_input
        
        input_text = self.font_mono_normal.render(placeholder, True, 
                                                 (255, 255, 255) if puzzle_input else (100, 100, 100))
        self.screen.blit(input_text, (field_x + 8, field_y + 6))
        
        # Cursor (blinking line at end of text)
        if puzzle_input:
            text_width = self.font_mono_normal.size(puzzle_input)[0]
            cursor_x = field_x + 8 + text_width
            pygame.draw.line(self.screen, (255, 255, 255), 
                           (cursor_x, field_y + 4), (cursor_x, field_y + 28), 2)
        
        # Confirm button
        button_width = 100
        button_height = 32
        button_x = SCREEN_WIDTH - 16 - button_width
        button_y = field_y
        
        button_rect = pygame.Rect(button_x, button_y, button_width, button_height)
        button_color = COLOR_HAZARD_BLUE if puzzle_input else (50, 80, 120)
        pygame.draw.rect(self.screen, button_color, button_rect)
        pygame.draw.rect(self.screen, COLOR_PUZZLE_BORDER, button_rect, 2)
        
        button_text = self.font_mono_small.render("SUBMIT", True, (255, 255, 255))
        button_text_rect = button_text.get_rect(center=button_rect.center)
        self.screen.blit(button_text, button_text_rect)
        
        # Instructions
        instr_text = self.font_mono_tiny.render("Enter to submit • Backspace to delete", True, (150, 150, 150))
        instr_rect = instr_text.get_rect(topleft=(16, input_y + 40))
        self.screen.blit(instr_text, instr_rect)
    
    def render(self, game_state):
        """Main render function."""
        # Clear screen
        pygame.draw.rect(self.screen, COLOR_DARK_BG, (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        
        # Background stars
        for star in game_state.bg_stars:
            color = int((0.4 + star['radius'] * 0.3) * 255)
            pygame.draw.circle(self.screen, (200, 220, 255),
                             (int(star['x']), int(star['y'])), star['radius'])
        
        # Map
        self.draw_map(game_state.game_map)
        
        # Storm clouds
        self.draw_storm_clouds(game_state.storm_time)
        
        # Lightning
        self.draw_lightning_bolts(game_state.lightning_bolts)
        
        # Entities
        for entity in game_state.entities:
            self.draw_entity(entity, game_state.storm_time, game_state.solved_trials)
        
        # Player (if not game over)
        if game_state.state != STATE_WIN and game_state.state != STATE_LOSE:
            self.draw_player(game_state.player)
        
        # Particles
        self.draw_particles(game_state.particles)
        
        # HUD
        self.draw_hud(game_state.player, game_state.solved_trials, game_state.difficulty)
        
        # Feedback text
        for feedback in game_state.feedbacks:
            alpha = int((feedback.time / feedback.max_time) * 255)
            feedback_text = self.font_mono_small.render(feedback.text, True, feedback.color)
            self.screen.blit(feedback_text, (int(feedback.x), int(feedback.y)))
        
        # State-specific overlays
        if game_state.state == STATE_PUZZLE and game_state.current_puzzle:
            self.draw_puzzle_overlay(game_state.current_puzzle, game_state.solved_trials)
            self.draw_answer_input(game_state.puzzle_input, game_state.current_puzzle.type)
        
        if game_state.state == STATE_DIALOGUE:
            self.draw_dialogue(game_state.dialogue_speaker, game_state.dialogue_text,
                             game_state.dialogue_color)
        
        if game_state.state == STATE_WIN:
            self.draw_win_screen(game_state.player, game_state.solved_trials)
        
        if game_state.state == STATE_LOSE:
            self.draw_lose_screen()
        
        pygame.display.flip()
