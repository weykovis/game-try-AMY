import pygame

class HUD:
    def __init__(self):
        self.font = pygame.font.Font(None, 36)
        self.score = 0
        self.display_score = 0
        self.lives = 3
        self.keys = 0
    
    def update(self):
        # 分数滚动效果
        if self.display_score < self.score:
            self.display_score = self.display_score * 0.9 + self.score * 0.1
            if abs(self.display_score - self.score) < 1:
                self.display_score = self.score
    
    def render(self, screen):
        # 创建半透明背景
        hud_surface = pygame.Surface((200, 100), pygame.SRCALPHA)
        hud_surface.fill((0, 0, 0, 128))
        screen.blit(hud_surface, (10, 10))
        
        # 渲染分数
        score_text = self.font.render(f"Score: {int(self.display_score)}", True, (255, 255, 255))
        screen.blit(score_text, (20, 20))
        
        # 渲染生命
        lives_text = self.font.render(f"Lives: {self.lives}", True, (255, 100, 100))
        screen.blit(lives_text, (20, 50))
        
        # 渲染钥匙
        keys_text = self.font.render(f"Keys: {self.keys}", True, (255, 215, 0))
        screen.blit(keys_text, (20, 80))