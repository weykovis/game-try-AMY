import pygame
from pygame.math import Vector2

class LightingSystem:
    """优化后的光照系统 - 使用预渲染遮罩法"""
    
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        # 预渲染的光晕遮罩（不同大小和透明度）
        self.light_masks = self._pre_render_light_masks()
        
        # 迷雾表面（全屏黑色）
        self.fog_surface = pygame.Surface((screen_width, screen_height), pygame.SRCALPHA)
        self.fog_surface.fill((10, 10, 25, 220))  # 深蓝黑色迷雾
        
        # 已探索区域
        self.explored_surface = pygame.Surface((screen_width, screen_height), pygame.SRCALPHA)
        self.explored_surface.fill((0, 0, 0, 0))
        
        # 光源列表
        self.lights = []
        
        # 玩家光晕颜色（根据距离火炬变化）
        self.player_light_color = (255, 255, 200)  # 默认暖白色
        self.near_torch = False
    
    def _pre_render_light_masks(self):
        """预渲染不同大小的光晕遮罩，提高性能"""
        masks = {}
        sizes = [50, 100, 150, 200]  # 不同半径
        
        for radius in sizes:
            mask = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
            
            # 使用多层圆形叠加创建平滑光晕
            for i in range(10, 0, -1):
                r = int(radius * (i / 10))
                alpha = int(30 * (i / 10))  # 渐变透明度
                pygame.draw.circle(mask, (255, 255, 255, alpha), 
                                 (radius, radius), r)
            
            masks[radius] = mask
        
        return masks
    
    def update(self, player_pos, torch_traps=None, player_rect=None):
        """更新光照系统"""
        # 检测玩家是否靠近火炬
        self.near_torch = False
        if torch_traps and player_rect:
            for trap in torch_traps:
                trap_rect = trap.get_rect()
                distance = Vector2(player_rect.center).distance_to(Vector2(trap_rect.center))
                if distance < 150:  # 150像素内视为靠近
                    self.near_torch = True
                    break
        
        # 根据是否靠近火炬调整光晕颜色
        if self.near_torch:
            self.player_light_color = (255, 180, 100)  # 暖橙色
        else:
            self.player_light_color = (255, 255, 220)  # 冷白色
        
        # 更新已探索区域
        self._update_explored(player_pos)
    
    def _update_explored(self, player_pos):
        """更新已探索区域"""
        # 在玩家位置绘制半透明圆形，标记为已探索
        pygame.draw.circle(self.explored_surface, (0, 0, 0, 50), 
                          (int(player_pos.x), int(player_pos.y)), 120)
    
    def render(self, screen, player_pos):
        """渲染光照效果 - 使用预渲染遮罩法"""
        # 复制迷雾表面
        fog = self.fog_surface.copy()
        
        # 在玩家位置绘制光晕（使用预渲染遮罩）
        self._draw_light_fast(fog, player_pos, 100, self.player_light_color)
        
        # 混合已探索区域（降低迷雾密度）
        fog.blit(self.explored_surface, (0, 0), special_flags=pygame.BLEND_RGBA_SUB)
        
        # 绘制到屏幕
        screen.blit(fog, (0, 0))
    
    def _draw_light_fast(self, surface, position, radius, color):
        """快速绘制光晕 - 使用预渲染遮罩"""
        # 找到最接近的预渲染遮罩
        closest_radius = min(self.light_masks.keys(), 
                           key=lambda x: abs(x - radius))
        mask = self.light_masks[closest_radius]
        
        # 计算位置（居中）
        pos = (int(position.x - closest_radius), 
               int(position.y - closest_radius))
        
        # 使用BLEND_RGBA_SUB清除迷雾（创建光洞效果）
        surface.blit(mask, pos, special_flags=pygame.BLEND_RGBA_SUB)
        
        # 添加颜色光晕（可选）
        color_surface = pygame.Surface((closest_radius * 2, closest_radius * 2), pygame.SRCALPHA)
        for i in range(5, 0, -1):
            r = int(closest_radius * (i / 5) * 0.5)
            alpha = int(20 * (i / 5))
            pygame.draw.circle(color_surface, (*color, alpha), 
                             (closest_radius, closest_radius), r)
        surface.blit(color_surface, pos, special_flags=pygame.BLEND_RGBA_ADD)
    
    def reset_explored(self):
        """重置已探索区域"""
        self.explored_surface.fill((0, 0, 0, 0))
