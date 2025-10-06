import pygame
from game.paddle import Paddle
from game.ball import Ball
from game.sound_manager import SoundManager

WHITE = (255, 255, 255)
GRAY = (150, 150, 150)
GREEN = (0, 255, 0)
RED = (255, 100, 100)
YELLOW = (255, 255, 0)

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100
        
        # Initialize sound system
        self.sound_manager = SoundManager()
        
        # Game settings
        self.points_per_game = 5
        self.games_to_win = 0
        
        # Match state
        self.player_games_won = 0
        self.ai_games_won = 0
        self.player_score = 0
        self.ai_score = 0
        
        # Game objects
        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)

        # Fonts
        self.font = pygame.font.SysFont("Arial", 30)
        self.large_font = pygame.font.SysFont("Arial", 60, bold=True)
        self.medium_font = pygame.font.SysFont("Arial", 40)
        self.small_font = pygame.font.SysFont("Arial", 24)
        
        # State management
        self.game_state = 'menu'
        self.winner = None
        self.selected_option = 0

    def handle_input(self):
        """Handle player input during active gameplay"""
        if self.game_state == 'playing':
            keys = pygame.key.get_pressed()
            if keys[pygame.K_w]:
                self.player.move(-10, self.height)
            if keys[pygame.K_s]:
                self.player.move(10, self.height)

    def handle_menu_input(self, event):
        """Handle input on menu screen"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_option = (self.selected_option - 1) % 4
            elif event.key == pygame.K_DOWN:
                self.selected_option = (self.selected_option + 1) % 4
            elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                if self.selected_option == 0:
                    self.start_match(2)
                elif self.selected_option == 1:
                    self.start_match(3)
                elif self.selected_option == 2:
                    self.start_match(4)
                elif self.selected_option == 3:
                    return 'quit'
            elif event.key == pygame.K_3:
                self.start_match(2)
            elif event.key == pygame.K_5:
                self.start_match(3)
            elif event.key == pygame.K_7:
                self.start_match(4)
            elif event.key == pygame.K_ESCAPE:
                return 'quit'
        return 'continue'

    def handle_game_over_input(self, event):
        """Handle input on game over screen"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                self.next_game()
            elif event.key == pygame.K_ESCAPE:
                self.game_state = 'menu'
                self.reset_match()

    def handle_match_over_input(self, event):
        """Handle input on match over screen"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                self.game_state = 'menu'
                self.reset_match()
            elif event.key == pygame.K_ESCAPE or event.key == pygame.K_q:
                return 'quit'
        return 'continue'

    def start_match(self, games_to_win):
        """Initialize a new match"""
        self.games_to_win = games_to_win
        self.reset_match()
        self.game_state = 'playing'

    def reset_match(self):
        """Reset entire match"""
        self.player_games_won = 0
        self.ai_games_won = 0
        self.reset_game()

    def reset_game(self):
        """Reset current game"""
        self.player_score = 0
        self.ai_score = 0
        self.player.y = self.height // 2 - 50
        self.ai.y = self.height // 2 - 50
        self.ball.reset()

    def next_game(self):
        """Start next game in the match"""
        self.reset_game()
        self.game_state = 'playing'

    def update(self):
        """Update game state"""
        if self.game_state != 'playing':
            return
        
        self.ball.move(self.sound_manager)
        self.ball.check_collision(self.player, self.ai, self.sound_manager)

        # Check for scoring
        if self.ball.x <= 0:
            self.ai_score += 1
            self.sound_manager.play('score')
            self.check_game_winner()
            if self.game_state == 'playing':
                self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.sound_manager.play('score')
            self.check_game_winner()
            if self.game_state == 'playing':
                self.ball.reset()

        self.ai.auto_track(self.ball, self.height)

    def check_game_winner(self):
        """Check if current game is won"""
        if self.player_score >= self.points_per_game:
            self.player_games_won += 1
            self.check_match_winner()
        elif self.ai_score >= self.points_per_game:
            self.ai_games_won += 1
            self.check_match_winner()

    def check_match_winner(self):
        """Check if match is won"""
        if self.player_games_won >= self.games_to_win:
            self.game_state = 'match_over'
            self.winner = 'player'
            self.sound_manager.play('game_over')
        elif self.ai_games_won >= self.games_to_win:
            self.game_state = 'match_over'
            self.winner = 'ai'
            self.sound_manager.play('game_over')
        else:
            self.game_state = 'game_over'

    def render(self, screen):
        """Render appropriate screen"""
        if self.game_state == 'menu':
            self.render_menu(screen)
        elif self.game_state == 'playing':
            self.render_game(screen)
        elif self.game_state == 'game_over':
            self.render_game_over(screen)
        elif self.game_state == 'match_over':
            self.render_match_over(screen)

    def render_menu(self, screen):
        """Render main menu"""
        title = self.large_font.render("PING PONG", True, WHITE)
        title_rect = title.get_rect(center=(self.width//2, 100))
        screen.blit(title, title_rect)

        subtitle = self.small_font.render("Select Match Type", True, GRAY)
        subtitle_rect = subtitle.get_rect(center=(self.width//2, 160))
        screen.blit(subtitle, subtitle_rect)

        options = [
            ("Best of 3  (First to 2 wins)", 0),
            ("Best of 5  (First to 3 wins)", 1),
            ("Best of 7  (First to 4 wins)", 2),
            ("Exit", 3)
        ]

        y_start = 240
        for text, index in options:
            color = YELLOW if index == self.selected_option else WHITE
            option_text = self.medium_font.render(text, True, color)
            option_rect = option_text.get_rect(center=(self.width//2, y_start + index * 60))
            screen.blit(option_text, option_rect)
            
            if index == self.selected_option:
                pygame.draw.rect(screen, YELLOW, 
                               (option_rect.left - 20, option_rect.top, 
                                option_rect.width + 40, option_rect.height), 3)

        controls = self.small_font.render("↑↓ Navigate  |  ENTER Select  |  ESC Exit", True, GRAY)
        controls_rect = controls.get_rect(center=(self.width//2, 520))
        screen.blit(controls, controls_rect)

    def render_game(self, screen):
        """Render active gameplay"""
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width//2, 0), (self.width//2, self.height))

        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width//4, 20))
        screen.blit(ai_text, (self.width * 3//4, 20))

        match_score = self.small_font.render(
            f"Games: Player {self.player_games_won} - {self.ai_games_won} AI", 
            True, GRAY
        )
        match_rect = match_score.get_rect(center=(self.width//2, 560))
        screen.blit(match_score, match_rect)

    def render_game_over(self, screen):
        """Render game over screen"""
        self.render_game(screen)
        
        overlay = pygame.Surface((self.width, self.height))
        overlay.set_alpha(200)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        if self.player_score >= self.points_per_game:
            result_text = self.large_font.render("PLAYER WINS GAME!", True, GREEN)
        else:
            result_text = self.large_font.render("AI WINS GAME!", True, RED)
        
        result_rect = result_text.get_rect(center=(self.width//2, self.height//2 - 60))
        screen.blit(result_text, result_rect)

        standing_text = self.medium_font.render(
            f"Match Score: {self.player_games_won} - {self.ai_games_won}", 
            True, WHITE
        )
        standing_rect = standing_text.get_rect(center=(self.width//2, self.height//2 + 10))
        screen.blit(standing_text, standing_rect)

        continue_text = self.small_font.render("Press SPACE to continue", True, YELLOW)
        continue_rect = continue_text.get_rect(center=(self.width//2, self.height//2 + 70))
        screen.blit(continue_text, continue_rect)

        exit_text = self.small_font.render("ESC to return to menu", True, GRAY)
        exit_rect = exit_text.get_rect(center=(self.width//2, self.height//2 + 105))
        screen.blit(exit_text, exit_rect)

    def render_match_over(self, screen):
        """Render match over screen"""
        overlay = pygame.Surface((self.width, self.height))
        overlay.set_alpha(220)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        if self.winner == 'player':
            winner_text = self.large_font.render("PLAYER WINS MATCH!", True, GREEN)
        else:
            winner_text = self.large_font.render("AI WINS MATCH!", True, RED)

        winner_rect = winner_text.get_rect(center=(self.width//2, self.height//2 - 60))
        screen.blit(winner_text, winner_rect)

        final_score = self.medium_font.render(
            f"Final: {self.player_games_won} - {self.ai_games_won}", 
            True, WHITE
        )
        score_rect = final_score.get_rect(center=(self.width//2, self.height//2 + 10))
        screen.blit(final_score, score_rect)

        pygame.draw.line(screen, WHITE, 
                        (self.width//2 - 150, self.height//2 + 50), 
                        (self.width//2 + 150, self.height//2 + 50), 2)

        replay_text = self.small_font.render("Press R to Play Again", True, YELLOW)
        quit_text = self.small_font.render("Press Q to Quit", True, GRAY)
        
        replay_rect = replay_text.get_rect(center=(self.width//2, self.height//2 + 90))
        quit_rect = quit_text.get_rect(center=(self.width//2, self.height//2 + 125))
        
        screen.blit(replay_text, replay_rect)
        screen.blit(quit_text, quit_rect)