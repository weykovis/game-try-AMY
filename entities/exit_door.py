import pygame
from pygame.math import Vector2

class ExitDoor:
    """关卡出口门 - 玩家触碰后进入下一关"""
    
    def __init__(self, x, y):
        self.position = Vector2(x, y)
        self.width = 32
        self.height = 48
        self.is_open = True
        self.animation_frame = 0
    
    def update(self):
        """更新门动画"""
        self.animation_frame += 0.1
    
    def get_rect(self):
        """获取碰撞矩形"""
        return pygame.Rect(self.position.x, self.position.y, 
                          self.width, self.height)
    
    def check_collision(self, player_rect):
        """检查是否与玩家碰撞"""
        return self.get_rect().colliderect(player_rect)
    
    def render(self, screen):
        """渲染出口门 - 模仿原版像素风格"""
        x = int(self.position.x)
        y = int(self.position.y)
        
        # 门框（棕色木质）
        pygame.draw.rect(screen, (139, 90, 43), 
                        (x, y, self.width, self.height))
        
        # 门内黑色区域
        pygame.draw.rect(screen, (40, 30, 20), 
                        (x + 4, y + 4, self.width - 8, self.height - 8))
        
        # 门把手（金色）
        pygame.draw.circle(screen, (255, 215, 0), 
                          (x + 24, y + 24), 3)
        
        # 闪烁效果表示门是激活状态
        if self.is_open:
            flash = int(100 + 50 * (pygame.time.get_ticks() % 1000 / 1000))
            glow_surface = pygame.Surface((self.width + 10, self.height + 10), pygame.SRCALPHA)
            pygame.draw.rect(glow_surface, (255, 215, 0, flash), 
                           (0, 0, self.width + 10, self.height + 10), 2)
            screen.blit(glow_surface, (x - 5, y - 5))
