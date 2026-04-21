"""Main game entry point."""

import sys
import pygame
from constants import *
from game import GameState
from renderer import GameRenderer


class Game:
    """Main game class."""
    
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Zeus Jupiter Survival")
        self.clock = pygame.time.Clock()
        self.running = True
        
        self.game_state = GameState()
        self.renderer = GameRenderer(self.screen)
        
        # Track which keys are currently pressed
        self.keys_pressed = {}
    
    def handle_events(self):
        """Handle user input and window events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                self.keys_pressed[event.unicode.lower() if event.unicode else event.key] = True
                
                # Handle special keys
                if event.key == pygame.K_UP:
                    self.keys_pressed['up'] = True
                elif event.key == pygame.K_DOWN:
                    self.keys_pressed['down'] = True
                elif event.key == pygame.K_LEFT:
                    self.keys_pressed['left'] = True
                elif event.key == pygame.K_RIGHT:
                    self.keys_pressed['right'] = True
                
                # Handle puzzle input
                if self.game_state.state == STATE_PUZZLE:
                    if event.key == pygame.K_RETURN:
                        self.game_state.submit_puzzle_answer(self.game_state.puzzle_input)
                        self.game_state.puzzle_input = ""
                    elif event.key == pygame.K_BACKSPACE:
                        self.game_state.puzzle_input = self.game_state.puzzle_input[:-1]
                    elif event.unicode and event.unicode.isprintable():
                        self.game_state.puzzle_input += event.unicode
            
            elif event.type == pygame.KEYUP:
                key_name = event.unicode.lower() if event.unicode else event.key
                if key_name in self.keys_pressed:
                    del self.keys_pressed[key_name]
                
                # Handle special keys
                if event.key == pygame.K_UP and 'up' in self.keys_pressed:
                    del self.keys_pressed['up']
                elif event.key == pygame.K_DOWN and 'down' in self.keys_pressed:
                    del self.keys_pressed['down']
                elif event.key == pygame.K_LEFT and 'left' in self.keys_pressed:
                    del self.keys_pressed['left']
                elif event.key == pygame.K_RIGHT and 'right' in self.keys_pressed:
                    del self.keys_pressed['right']
    
    def update(self, dt):
        """Update game logic."""
        self.game_state.update(dt, self.keys_pressed)
    
    def render(self):
        """Render the game."""
        self.renderer.render(self.game_state)
    
    def run(self):
        """Main game loop."""
        while self.running:
            self.handle_events()
            
            # Cap at 60 FPS
            dt = self.clock.tick(FPS) / 1000.0
            dt = min(dt, 0.05)  # Cap delta time to prevent large jumps
            
            self.update(dt)
            self.render()
        
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()
