import pygame
from pygame.math import Vector2

class ModernHUD:
    """现代化HUD系统 - 半透明叠加层，动态动效，抗锯齿字体"""
    
    def __init__(self):
        # 加载抗锯齿矢量字体
        try:
            self.font_large = pygame.font.Font(None, 48)
            self.font_medium = pygame.font.Font(None, 36)
            self.font_small = pygame.font.Font(None, 24)
        except:
            # 如果系统字体加载失败，使用默认字体
            self.font_large = pygame.font.SysFont("arial", 48)
            self.font_medium = pygame.font.SysFont("arial", 36)
            self.font_small = pygame.font.SysFont("arial", 24)
        
        # 分数平滑滚动
        self.score = 0
        self.display_score = 0.0
        self.lives = 3
        self.keys = 0
        self.level = 1
        
        # HUD位置配置
        self.hud_padding = 15
        self.hud_spacing = 35
        
    def update(self):
        """更新HUD状态 - 使用lerp实现分数平滑滚动"""
        # 使用线性插值(lerp)实现分数平滑滚动
        if abs(self.display_score - self.score) > 0.5:
            self.display_score = self.display_score + (self.score - self.display_score) * 0.1
        else:
            self.display_score = float(self.score)
    
    def add_score(self, points):
        """增加分数"""
        self.score += points
    
    def update_lives(self, lives):
        """更新生命数"""
        self.lives = lives
    
    def update_keys(self, keys):
        """更新钥匙数"""
        self.keys = keys
    
    def set_level(self, level):
        """设置当前关卡"""
        self.level = level
    
    def render(self, screen):
        """渲染半透明HUD叠加层"""
        # 创建半透明背景面板
        panel_width = 200
        panel_height = 140
        panel_surface = pygame.Surface((panel_width, panel_height), pygame.SRCALPHA)
        panel_surface.fill((0, 0, 0, 128))  # 半透明黑色背景
        
        # 绘制HUD面板（左上角）
        screen.blit(panel_surface, (10, 10))
        
        # 渲染分数（使用抗锯齿字体）
        score_text = self.font_medium.render(f"Score: {int(self.display_score)}", True, (255, 255, 255))
        screen.blit(score_text, (20, 20))
        
        # 渲染生命
        lives_text = self.font_medium.render(f"Lives: {self.lives}", True, (255, 100, 100))
        screen.blit(lives_text, (20, 55))
        
        # 渲染钥匙
        keys_text = self.font_medium.render(f"Keys: {self.keys}", True, (255, 215, 0))
        screen.blit(keys_text, (20, 90))
        
        # 渲染关卡（右上角）
        level_text = self.font_medium.render(f"Level: {self.level}", True, (255, 255, 255))
        level_rect = level_text.get_rect(topright=(790, 20))
        screen.blit(level_text, level_rect)
        
        # 渲染操作提示（半透明，底部中央）
        hint_surface = pygame.Surface((400, 30), pygame.SRCALPHA)
        hint_surface.fill((0, 0, 0, 100))
        screen.blit(hint_surface, (200, 560))
        
        hint_text = self.font_small.render("WASD/Arrows: Move | Space: Jump | J: Shoot | N: Next Level", 
                                          True, (200, 200, 200))
        hint_rect = hint_text.get_rect(center=(400, 575))
        screen.blit(hint_text, hint_rect)