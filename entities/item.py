import pygame
from pygame.math import Vector2

class Item:
    """原版风格的物品类"""
    
    def __init__(self, x, y, item_type='gem'):
        self.position = Vector2(x, y)
        self.type = item_type
        self.collected = False
        self.width = 24
        self.height = 24
        self.animation_offset = 0
        
        # 原版风格颜色
        self.colors = {
            'gem': (0, 255, 255),      # 青色钻石
            'ruby': (255, 0, 0),       # 红色
            'emerald': (0, 255, 0),    # 绿色
            'sapphire': (0, 100, 255), # 蓝色
            'trophy': (255, 215, 0),   # 金色
            'key': (255, 255, 0)       # 黄色
        }
    
    def update(self):
        """更新物品动画"""
        self.animation_offset += 0.1
    
    def on_collect(self, player):
        """被收集时调用"""
        if not self.collected:
            self.collected = True
            
            if self.type == 'gem':
                player.score += 100
            elif self.type == 'ruby':
                player.score += 200
            elif self.type == 'emerald':
                player.score += 300
            elif self.type == 'sapphire':
                player.score += 400
            elif self.type == 'trophy':
                player.score += 1000
            elif self.type == 'key':
                player.keys += 1
    
    def get_rect(self):
        """获取碰撞矩形"""
        return pygame.Rect(self.position.x, self.position.y, 
                          self.width, self.height)
    
    def render(self, screen):
        """渲染原版风格物品"""
        if self.collected:
            return
        
        x = int(self.position.x)
        y = int(self.position.y)
        color = self.colors.get(self.type, (255, 255, 255))
        
        # 浮动动画
        float_y = int(3 * (pygame.time.get_ticks() % 1000 / 1000))
        y += float_y
        
        if self.type == 'gem':
            # 原版青色钻石风格
            # 钻石主体（菱形）
            points = [
                (x + 12, y),      # 顶点
                (x + 24, y + 8),  # 右上
                (x + 12, y + 24), # 底点
                (x, y + 8)        # 左上
            ]
            pygame.draw.polygon(screen, color, points)
            
            # 内部高光
            highlight_points = [
                (x + 12, y + 4),
                (x + 18, y + 8),
                (x + 12, y + 12),
                (x + 6, y + 8)
            ]
            pygame.draw.polygon(screen, (200, 255, 255), highlight_points)
            
        elif self.type == 'trophy':
            # 奖杯
            pygame.draw.rect(screen, color, (x + 8, y + 8, 8, 12))
            pygame.draw.rect(screen, color, (x + 4, y + 4, 16, 4))
            pygame.draw.rect(screen, color, (x + 8, y + 20, 8, 4))
            
        elif self.type == 'key':
            # 钥匙
            pygame.draw.circle(screen, color, (x + 6, y + 6), 4)
            pygame.draw.rect(screen, color, (x + 6, y + 6, 14, 3))
            pygame.draw.rect(screen, color, (x + 16, y + 9, 4, 6))
            
        else:
            # 默认菱形
            points = [
                (x + 12, y),
                (x + 24, y + 12),
                (x + 12, y + 24),
                (x, y + 12)
            ]
            pygame.draw.polygon(screen, color, points)
