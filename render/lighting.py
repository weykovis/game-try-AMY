import pygame

class Lighting:
    def render(self, screen, player_pos):
        # 创建圆形光晕 - 使用较小的光晕，不影响其他元素
        light_surface = pygame.Surface((200, 200), pygame.SRCALPHA)
        pygame.draw.circle(light_surface, (255, 255, 200, 80), (100, 100), 80)
        screen.blit(light_surface, (int(player_pos.x) - 100, int(player_pos.y) - 100), special_flags=pygame.BLEND_RGBA_ADD)