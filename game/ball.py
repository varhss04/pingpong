import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])
        self.max_speed = 15

    def move(self, sound_manager=None):
        self.x += self.velocity_x
        self.y += self.velocity_y

        # Top and bottom wall collision
        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.velocity_y *= -1
            self.y = max(0, min(self.y, self.screen_height - self.height))
            if sound_manager:
                sound_manager.play('wall_bounce')

    def check_collision(self, player, ai, sound_manager=None):
        """Enhanced collision detection with position correction"""
        ball_rect = self.rect()
        player_rect = player.rect()
        ai_rect = ai.rect()
        
        # Check collision with player paddle (left side)
        if ball_rect.colliderect(player_rect) and self.velocity_x < 0:
            self.velocity_x *= -1
            self.x = player_rect.right
            self._add_spin(player)
            if sound_manager:
                sound_manager.play('paddle_hit')
            
        # Check collision with AI paddle (right side)
        elif ball_rect.colliderect(ai_rect) and self.velocity_x > 0:
            self.velocity_x *= -1
            self.x = ai_rect.left - self.width
            self._add_spin(ai)
            if sound_manager:
                sound_manager.play('paddle_hit')
    
    def _add_spin(self, paddle):
        """Add spin based on where ball hits the paddle"""
        paddle_center = paddle.y + paddle.height / 2
        ball_center = self.y + self.height / 2
        relative_hit = (ball_center - paddle_center) / (paddle.height / 2)
        
        self.velocity_y += relative_hit * 2
        
        # Gradually increase speed
        speed_increase = 1.05
        self.velocity_x *= speed_increase
        self.velocity_y *= speed_increase
        
        # Cap maximum speed
        if abs(self.velocity_x) > self.max_speed:
            self.velocity_x = self.max_speed if self.velocity_x > 0 else -self.max_speed
        if abs(self.velocity_y) > self.max_speed:
            self.velocity_y = self.max_speed if self.velocity_y > 0 else -self.max_speed

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)