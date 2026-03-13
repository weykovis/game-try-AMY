import pygame
import random
from pygame.math import Vector2

class Particle:
    """单个粒子"""
    def __init__(self, position, velocity, color, lifetime, size=3):
        self.position = Vector2(position)
        self.velocity = Vector2(velocity)
        self.color = color
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.size = size
        self.alive = True
        self.gravity = 0.3
    
    def update(self):
        """更新粒子状态"""
        # 应用重力
        self.velocity.y += self.gravity
        
        # 更新位置
        self.position += self.velocity
        
        # 减少寿命
        self.lifetime -= 1
        if self.lifetime <= 0:
            self.alive = False
    
    def render(self, screen):
        """渲染粒子"""
        if not self.alive:
            return
        
        # 计算透明度（随时间淡出）
        alpha = int(255 * (self.lifetime / self.max_lifetime))
        
        # 创建粒子表面
        particle_surface = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
        pygame.draw.circle(particle_surface, (*self.color, alpha), 
                          (self.size, self.size), self.size)
        
        # 绘制到屏幕
        screen.blit(particle_surface, 
                   (int(self.position.x - self.size), int(self.position.y - self.size)))

class ParticleSystem:
    """粒子系统管理器"""
    def __init__(self):
        self.particles = []
    
    def add_particle(self, position, velocity, color, lifetime, size=3):
        """添加单个粒子"""
        self.particles.append(Particle(position, velocity, color, lifetime, size))
    
    def emit(self, position, count, color_range, velocity_range, lifetime_range):
        """发射一组粒子"""
        for _ in range(count):
            # 随机速度
            velocity = Vector2(
                random.uniform(velocity_range[0], velocity_range[1]),
                random.uniform(velocity_range[2], velocity_range[3])
            )
            
            # 随机颜色
            color = (
                random.randint(color_range[0], color_range[1]),
                random.randint(color_range[2], color_range[3]),
                random.randint(color_range[4], color_range[5])
            )
            
            # 随机寿命
            lifetime = random.randint(lifetime_range[0], lifetime_range[1])
            
            # 添加粒子
            self.add_particle(position, velocity, color, lifetime)
    
    def emit_gem_collect(self, position):
        """宝石收集时的粒子效果"""
        self.emit(
            position=position,
            count=15,
            color_range=(200, 255, 200, 255, 0, 100),  # 金色/黄色
            velocity_range=(-3, 3, -5, -2),  # 向上飞溅
            lifetime_range=(20, 40)
        )
    
    def emit_death(self, position):
        """角色死亡时的粒子效果"""
        self.emit(
            position=position,
            count=30,
            color_range=(200, 255, 0, 100, 0, 50),  # 红色/橙色
            velocity_range=(-5, 5, -8, 2),  # 向四周飞溅
            lifetime_range=(30, 60)
        )
    
    def emit_jump(self, position):
        """跳跃时的粒子效果"""
        self.emit(
            position=position,
            count=8,
            color_range=(150, 200, 150, 200, 150, 200),  # 灰色尘埃
            velocity_range=(-2, 2, -1, 1),  # 轻微飞溅
            lifetime_range=(10, 20)
        )
    
    def update(self):
        """更新所有粒子"""
        for particle in self.particles:
            particle.update()
        
        # 移除死亡的粒子
        self.particles = [p for p in self.particles if p.alive]
    
    def render(self, screen):
        """渲染所有粒子"""
        for particle in self.particles:
            particle.render(screen)