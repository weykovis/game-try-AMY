import pygame
from pygame.math import Vector2

class Minimap:
    """小地图系统 - 实时显示关卡概览"""
    
    def __init__(self, map_width, map_height, tile_size=32):
        self.map_width = map_width
        self.map_height = map_height
        self.tile_size = tile_size
        
        # 小地图尺寸
        self.minimap_width = 150
        self.minimap_height = 100
        self.scale_x = self.minimap_width / (map_width * tile_size)
        self.scale_y = self.minimap_height / (map_height * tile_size)
        
        # 小地图位置（右下角）
        self.position = (640, 480)
        
        # 小地图表面
        self.surface = pygame.Surface((self.minimap_width, self.minimap_height), pygame.SRCALPHA)
        
        # 缓存数据
        self.tiles = []
        self.enemies = []
        self.items = []
        self.player_pos = Vector2(0, 0)
    
    def update(self, tiles, enemies, items, player_pos):
        """更新小地图数据"""
        self.tiles = tiles
        self.enemies = enemies
        self.items = items
        self.player_pos = player_pos
    
    def render(self, screen):
        """渲染小地图"""
        # 清空小地图表面
        self.surface.fill((0, 0, 0, 180))  # 半透明黑色背景
        
        # 绘制地图边界
        pygame.draw.rect(self.surface, (100, 100, 100, 255), 
                        (0, 0, self.minimap_width, self.minimap_height), 2)
        
        # 绘制地图瓦片（简化表示）
        for y, row in enumerate(self.tiles):
            for x, tile in enumerate(row):
                if tile == 1:
                    # 计算小地图上的位置
                    mini_x = int(x * self.tile_size * self.scale_x)
                    mini_y = int(y * self.tile_size * self.scale_y)
                    mini_w = max(1, int(self.tile_size * self.scale_x))
                    mini_h = max(1, int(self.tile_size * self.scale_y))
                    
                    pygame.draw.rect(self.surface, (139, 90, 43, 200), 
                                   (mini_x, mini_y, mini_w, mini_h))
        
        # 绘制物品（绿色点）
        for item in self.items:
            if not item.collected:
                mini_x = int(item.position.x * self.scale_x)
                mini_y = int(item.position.y * self.scale_y)
                pygame.draw.circle(self.surface, (0, 255, 0, 255), (mini_x, mini_y), 2)
        
        # 绘制敌人（红色点）
        for enemy in self.enemies:
            if enemy.alive:
                mini_x = int(enemy.position.x * self.scale_x)
                mini_y = int(enemy.position.y * self.scale_y)
                pygame.draw.circle(self.surface, (255, 0, 0, 255), (mini_x, mini_y), 3)
        
        # 绘制玩家（蓝色点，带方向指示）
        player_mini_x = int(self.player_pos.x * self.scale_x)
        player_mini_y = int(self.player_pos.y * self.scale_y)
        pygame.draw.circle(self.surface, (0, 150, 255, 255), 
                          (player_mini_x, player_mini_y), 4)
        
        # 绘制到小地图边框
        border_surface = pygame.Surface((self.minimap_width + 4, self.minimap_height + 4), pygame.SRCALPHA)
        pygame.draw.rect(border_surface, (200, 200, 200, 255), 
                        (0, 0, self.minimap_width + 4, self.minimap_height + 4), 2)
        border_surface.blit(self.surface, (2, 2))
        
        # 绘制到屏幕
        screen.blit(border_surface, self.position)
        
        # 绘制标签
        font = pygame.font.Font(None, 20)
        label = font.render("Minimap", True, (255, 255, 255))
        screen.blit(label, (self.position[0], self.position[1] - 20))
