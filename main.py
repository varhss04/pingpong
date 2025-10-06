import pygame
from game.game_engine import GameEngine

# Initialize pygame/Start application
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Best of X Match")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Game engine
engine = GameEngine(WIDTH, HEIGHT)

def main():
    running = True
    while running:
        SCREEN.fill(BLACK)
        
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # State-specific event handling
            if engine.game_state == 'menu':
                action = engine.handle_menu_input(event)
                if action == 'quit':
                    running = False
            elif engine.game_state == 'game_over':
                engine.handle_game_over_input(event)
            elif engine.game_state == 'match_over':
                action = engine.handle_match_over_input(event)
                if action == 'quit':
                    running = False

        # Continuous input handling (for gameplay)
        engine.handle_input()

        # Update game logic
        engine.update()
        
        # Render everything
        engine.render(SCREEN)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()