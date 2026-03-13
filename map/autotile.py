import pygame

class AutoTileSystem:
    """智能平铺系统 - 原版蓝色砖块风格"""
    
    # 原版风格颜色 - 深蓝色砖块
    BRICK_DARK = (0, 0, 139)      # 深蓝
    BRICK_MAIN = (0, 0, 200)      # 主蓝色
    BRICK_LIGHT = (50, 50, 255)   # 亮蓝
    BRICK_HIGHLIGHT = (100, 100, 255)  # 高光
    
    def __init__(self):
        self.tile_size = 32
        self.tile_variants = {
            0: 'isolated', 1: 'left_end', 2: 'bottom_end', 3: 'bottom_left',
            4: 'right_end', 5: 'horizontal', 6: 'bottom_right', 7: 'bottom_t',
            8: 'top_end', 9: 'top_left', 10: 'vertical', 11: 'left_t',
            12: 'top_right', 13: 'top_t', 14: 'right_t', 15: 'cross'
        }
    
    def get_tile_variant(self, tiles, x, y):
        """根据邻居瓦片确定当前瓦片的变体类型"""
        if y < 0 or y >= len(tiles) or x < 0 or x >= len(tiles[0]):
            return 'isolated'
        
        if tiles[y][x] != 1:
            return 'isolated'
        
        # 计算邻居掩码
        mask = 0
        # 上 (8)
        if y > 0 and tiles[y-1][x] == 1:
            mask |= 8
        # 右 (4)
        if x < len(tiles[0]) - 1 and tiles[y][x+1] == 1:
            mask |= 4
        # 下 (2)
        if y < len(tiles) - 1 and tiles[y+1][x] == 1:
            mask |= 2
        # 左 (1)
        if x > 0 and tiles[y][x-1] == 1:
            mask |= 1
        
        return self.tile_variants.get(mask, 'isolated')
    
    def render_tile(self, screen, x, y, variant):
        """渲染原版风格的蓝色砖块"""
        px = x * self.tile_size
        py = y * self.tile_size
        
        # 基础砖块（深蓝）
        pygame.draw.rect(screen, self.BRICK_DARK, 
                        (px, py, self.tile_size, self.tile_size))
        
        # 内部主蓝色区域
        pygame.draw.rect(screen, self.BRICK_MAIN, 
                        (px + 2, py + 2, self.tile_size - 4, self.tile_size - 4))
        
        # 砖块纹理 - 原版风格的横向条纹
        for i in range(4):
            stripe_y = py + 6 + i * 6
            pygame.draw.rect(screen, self.BRICK_LIGHT, 
                           (px + 2, stripe_y, self.tile_size - 4, 3))
        
        # 高光（顶部）
        pygame.draw.rect(screen, self.BRICK_HIGHLIGHT, 
                        (px + 2, py + 2, self.tile_size - 4, 2))
        
        # 根据变体绘制边缘
        if variant in ['left_end', 'top_left', 'bottom_left', 'left_t']:
            pygame.draw.rect(screen, self.BRICK_LIGHT, 
                           (px, py, 2, self.tile_size))
        
        if variant in ['right_end', 'top_right', 'bottom_right', 'right_t']:
            pygame.draw.rect(screen, self.BRICK_DARK, 
                           (px + self.tile_size - 2, py, 2, self.tile_size))
        
        if variant in ['top_end', 'top_left', 'top_right', 'top_t']:
            pygame.draw.rect(screen, self.BRICK_HIGHLIGHT, 
                           (px, py, self.tile_size, 2))
        
        if variant in ['bottom_end', 'bottom_left', 'bottom_right', 'bottom_t']:
            pygame.draw.rect(screen, self.BRICK_DARK, 
                           (px, py + self.tile_size - 2, self.tile_size, 2))
    
    def _draw_brick_pattern(self, screen, px, py):
        """绘制砖块纹理图案"""
        # 原版风格：横向条纹
        for i in range(4):
            stripe_y = py + 4 + i * 7
            pygame.draw.rect(screen, self.BRICK_LIGHT, 
                           (px + 2, stripe_y, self.tile_size - 4, 3))
