import pygame
from pygame.math import Vector2

class Enemy:
    """原版风格的敌人 - 紫色圆形带刺"""
    
    def __init__(self, position):
        self.position = Vector2(position)
        self.width = 32
        self.height = 32
        self.alive = True
        self.animation_frame = 0
        
        # 原版风格：紫色
        self.color = (200, 0, 200)  # 紫色
        self.spike_color = (255, 100, 255)  # 亮紫色刺
        self.eye_color = (255, 255, 255)  # 白色眼睛
        self.pupil_color = (0, 0, 0)  # 黑色瞳孔
    
    def update(self, tiles):
        """更新敌人动画"""
        if not self.alive:
            return
        
        self.animation_frame += 0.1
        
        # 简单的巡逻逻辑（左右移动）
        # 这里可以实现更复杂的AI
    
    def get_rect(self):
        """获取碰撞矩形"""
        return pygame.Rect(self.position.x, self.position.y, 
                          self.width, self.height)
    
    def render(self, screen):
        """渲染原版风格敌人 - 紫色圆形带刺"""
        if not self.alive:
            return
        
        x = int(self.position.x)
        y = int(self.position.y)
        center_x = x + self.width // 2
        center_y = y + self.height // 2
        
        # 刺的动画
        spike_offset = int(3 * (pygame.time.get_ticks() % 500 / 500))
        
        # 绘制刺（8个方向）
        spike_length = 8 + spike_offset
        for angle in range(0, 360, 45):
            import math
            rad = math.radians(angle)
            spike_x = center_x + int(12 * math.cos(rad))
            spike_y = center_y + int(12 * math.sin(rad))
            spike_end_x = center_x + int((12 + spike_length) * math.cos(rad))
            spike_end_y = center_y + int((12 + spike_length) * math.sin(rad))
            pygame.draw.line(screen, self.spike_color, 
                           (spike_x, spike_y), (spike_end_x, spike_end_y), 3)
        
        # 绘制主体（紫色圆形）
        pygame.draw.circle(screen, self.color, (center_x, center_y), 12)
        
        # 绘制眼睛（白色）
        eye_y = center_y - 2
        pygame.draw.circle(screen, self.eye_color, (center_x - 4, eye_y), 3)
        pygame.draw.circle(screen, self.eye_color, (center_x + 4, eye_y), 3)
        
        # 绘制瞳孔（黑色）
        pygame.draw.circle(screen, self.pupil_color, (center_x - 4, eye_y), 1)
        pygame.draw.circle(screen, self.pupil_color, (center_x + 4, eye_y), 1)
