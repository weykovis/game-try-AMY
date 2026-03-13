import pygame

class Bullet:
    def __init__(self, x, y, direction):
        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(direction * 10, 0)
        self.width = 8
        self.height = 8
        self.alive = True
    
    def update(self, tiles):
        # 更新位置
        self.position += self.velocity
        
        # 检测与地图的碰撞
        tile_size = 32
        for y, row in enumerate(tiles):
            for x, tile in enumerate(row):
                if tile == 1:
                    tile_rect = pygame.Rect(x * tile_size, y * tile_size, tile_size, tile_size)
                    bullet_rect = pygame.Rect(self.position.x, self.position.y, self.width, self.height)
                    if bullet_rect.colliderect(tile_rect):
                        self.alive = False
                        return
        
        # 检测是否超出屏幕
        if self.position.x < 0 or self.position.x > 800:
            self.alive = False
    
    def render(self, screen):
        if self.alive:
            pygame.draw.circle(screen, (255, 255, 0), 
                            (int(self.position.x), int(self.position.y)), 4)
    
    def get_rect(self):
        return pygame.Rect(self.position.x, self.position.y, self.width, self.height)