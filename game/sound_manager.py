import pygame
import os

class SoundManager:
    """Manages all game sound effects with error handling"""
    
    def __init__(self):
        # Initialize mixer with optimal settings
        try:
            pygame.mixer.init(44100, -16, 2, 512)
            self.sound_enabled = True
        except pygame.error as e:
            print(f"Warning: Could not initialize sound system: {e}")
            self.sound_enabled = False
            return
        
        # Sound file paths
        self.sound_paths = {
            'paddle_hit': 'sounds/paddle_hit.wav',
            'wall_bounce': 'sounds/wall_bounce.wav',
            'score': 'sounds/score.wav',
            'game_over': 'sounds/game_over.wav'
        }
        
        # Load sounds with error handling
        self.sounds = {}
        self._load_sounds()
    
    def _load_sounds(self):
        """Load all sound files with fallback for missing files"""
        for sound_name, sound_path in self.sound_paths.items():
            try:
                if os.path.exists(sound_path):
                    self.sounds[sound_name] = pygame.mixer.Sound(sound_path)
                    # Set volumes
                    if sound_name == 'paddle_hit':
                        self.sounds[sound_name].set_volume(0.6)
                    elif sound_name == 'wall_bounce':
                        self.sounds[sound_name].set_volume(0.4)
                    elif sound_name == 'score':
                        self.sounds[sound_name].set_volume(0.7)
                    elif sound_name == 'game_over':
                        self.sounds[sound_name].set_volume(0.8)
                else:
                    self.sounds[sound_name] = None
            except pygame.error as e:
                print(f"Warning: Could not load {sound_path}: {e}")
                self.sounds[sound_name] = None
    
    def play(self, sound_name):
        """Play a sound effect by name"""
        if not self.sound_enabled:
            return
        
        if sound_name in self.sounds and self.sounds[sound_name] is not None:
            self.sounds[sound_name].play()