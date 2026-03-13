import pygame
from physics.dave import Dave
from entities.bullet import Bullet

class Player:
    def __init__(self):
        self.dave = Dave()
        self.score = 0
        self.lives = 3
        self.keys = 0
        self.bullets = []
        self.facing_right = True
        self.last_shot_time = 0
        self.shoot_delay = 250  # 射击冷却时间（毫秒）
        self.dave.position = pygame.Vector2(100, 400)
        self.animation_frame = 0
        
        # 射击缓存系统
        self.shoot_buffered = False
        self.shoot_buffer_timer = 0
        self.shoot_buffer_duration = 100  # 100毫秒射击缓存
    
    def update(self, tiles, keys_pressed):
        """
        更新玩家状态 - 使用get_pressed()进行输入检测
        
        Args:
            tiles: 地图瓦片
            keys_pressed: pygame.key.get_pressed()返回的按键状态
        """
        # 更新Dave物理（传入keys_pressed）
        self.dave.update(tiles, keys_pressed)
        
        # 只有在移动时才更新动画帧
        if self.dave.velocity.x != 0:
            self.animation_frame += 0.25
        
        # 处理射击输入（使用get_pressed()）
        self._handle_shooting(keys_pressed)
        
        # 更新子弹
        for bullet in self.bullets:
            bullet.update(tiles)
        
        # 清理死亡的子弹
        self.bullets = [b for b in self.bullets if b.alive]
    
    def _handle_shooting(self, keys_pressed):
        """处理射击输入 - 支持输入缓存"""
        current_time = pygame.time.get_ticks()
        
        # 检测射击键按下（J键）
        if keys_pressed[pygame.K_j]:
            if not self.shoot_buffered:
                self.shoot_buffered = True
                self.shoot_buffer_timer = current_time
                # 立即尝试射击
                self._try_shoot()
        else:
            self.shoot_buffered = False
        
        # 检查缓存过期
        if self.shoot_buffered:
            if current_time - self.shoot_buffer_timer > self.shoot_buffer_duration:
                self.shoot_buffered = False
    
    def shoot(self):
        """射击 - 外部调用接口"""
        self._try_shoot()
    
    def _try_shoot(self):
        """尝试射击"""
        current_time = pygame.time.get_ticks()
        if current_time - self.last_shot_time > self.shoot_delay:
            direction = 1 if self.facing_right else -1
            bullet_x = self.dave.position.x + (28 if self.facing_right else 4)
            bullet_y = self.dave.position.y + 16
            bullet = Bullet(bullet_x, bullet_y, direction)
            self.bullets.append(bullet)
            self.last_shot_time = current_time
    
    def render(self, screen):
        """渲染原版像素风格角色"""
        x = int(self.dave.position.x)
        y = int(self.dave.position.y)
        
        # 原版Dave像素风格（32x32）
        # 红色帽子
        pygame.draw.rect(screen, (255, 0, 0), (x + 8, y, 16, 6))
        pygame.draw.rect(screen, (255, 0, 0), (x + 24, y + 2, 6, 4))
        
        # 脸部（肤色）
        pygame.draw.rect(screen, (255, 220, 180), (x + 8, y + 6, 16, 10))
        
        # 眼睛（黑色）
        if self.facing_right:
            pygame.draw.rect(screen, (0, 0, 0), (x + 18, y + 8, 4, 4))
        else:
            pygame.draw.rect(screen, (0, 0, 0), (x + 10, y + 8, 4, 4))
        
        # 身体（白色衬衫）
        pygame.draw.rect(screen, (255, 255, 255), (x + 8, y + 16, 16, 10))
        
        # 蓝色裤子
        pygame.draw.rect(screen, (0, 100, 200), (x + 8, y + 26, 16, 6))
        
        # 腿部（跑动动画）
        leg_offset = int((self.animation_frame % 2) * 4)
        pygame.draw.rect(screen, (255, 220, 180), (x + 8, y + 28, 6, 4))
        pygame.draw.rect(screen, (255, 220, 180), (x + 18, y + 28 + leg_offset, 6, 4))
        
        # 绘制子弹
        for bullet in self.bullets:
            bullet.render(screen)
