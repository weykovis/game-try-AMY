import pygame
import random
from pygame.math import Vector2

class TorchTrap:
    """原版风格的火炬陷阱 - 红色火焰"""
    
    def __init__(self, x, width):
        self.position = Vector2(x, 580)  # 底部位置
        self.width = width
        self.height = 20
        self.particles = []
    
    def update(self):
        """更新火焰动画"""
        # 生成火焰粒子
        if random.random() < 0.5:
            self.particles.append({
                'pos': Vector2(
                    self.position.x + random.randint(0, self.width),
                    self.position.y
                ),
                'velocity': Vector2(
                    random.uniform(-0.5, 0.5),
                    random.uniform(-3, -6)
                ),
                'lifetime': random.randint(20, 40),
                'max_lifetime': 40,
                'size': random.randint(2, 6)
            })
        
        # 更新粒子
        for p in self.particles:
            p['pos'] += p['velocity']
            p['lifetime'] -= 1
        
        # 移除死亡粒子
        self.particles = [p for p in self.particles if p['lifetime'] > 0]
    
    def get_rect(self):
        """获取碰撞矩形"""
        return pygame.Rect(self.position.x, self.position.y, 
                          self.width, self.height)
    
    def check_collision(self, player_rect):
        """检查是否与玩家碰撞"""
        return self.get_rect().colliderect(player_rect)
    
    def render(self, screen):
        """渲染原版风格火焰"""
        # 绘制火焰基底（红色到黄色渐变）
        for i in range(0, self.width, 4):
            x = self.position.x + i
            
            # 火焰高度波动
            flame_height = 12 + int(random.randint(2, 6))
            
            # 原版风格：红色火焰
            colors = [
                (255, 0, 0),     # 红色（底部）
                (255, 100, 0),   # 橙红
                (255, 200, 0),   # 橙色
                (255, 255, 100)  # 黄色（顶部）
            ]
            
            for j, color in enumerate(colors):
                height = flame_height - j * 3
                if height > 0:
                    pygame.draw.rect(screen, color,
                                   (x, self.position.y - height, 3, height))
        
        # 绘制粒子
        for p in self.particles:
            alpha = int(255 * (p['lifetime'] / p['max_lifetime']))
            size = int(p['size'] * (p['lifetime'] / p['max_lifetime']))
            
            # 粒子颜色（原版红色系）
            if p['lifetime'] > p['max_lifetime'] * 0.7:
                color = (255, 255, 100, alpha)
            elif p['lifetime'] > p['max_lifetime'] * 0.4:
                color = (255, 200, 0, alpha)
            else:
                color = (255, 50, 0, alpha)
            
            particle_surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
            pygame.draw.circle(particle_surface, color, (size, size), size)
            screen.blit(particle_surface, 
                       (int(p['pos'].x - size), int(p['pos'].y - size)))
