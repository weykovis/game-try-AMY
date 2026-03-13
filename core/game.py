import pygame
from pygame.math import Vector2
from entities.player import Player
from entities.torch_trap import TorchTrap
from entities.exit_door import ExitDoor
from map.loader import Map
from ui.hud import HUD
from render.particle_system import ParticleSystem

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("Dangerous Dave")
        self.is_game_over = False
        self.player = Player()
        self.map = Map()
        self.ui = HUD()
        self.particles = ParticleSystem()
        self.torch_traps = []
        self.exit_door = None
        self.current_level = 1
        self.load_level(self.current_level)
        
        # 原版风格
        self.bg_color = (0, 0, 0)
        self.hud_height = 40
        
        # 像素字体
        self.font = pygame.font.Font(None, 36)
    
    def load_level(self, level_num):
        self.current_level = level_num
        if level_num == 2:
            self.map.load_level2()
        elif level_num == 3:
            self.map.load_level3()
        else:
            level_file = f"assets/levels/level{level_num}.json"
            self.map.load(level_file)
        
        self.player.dave.position = pygame.Vector2(100, 400)
        self.player.bullets = []
        
        self.torch_traps = []
        self._create_torch_traps_intelligent()
        self._create_exit_door()
        
        self.is_game_over = False
    
    def _create_exit_door(self):
        if not self.map.tiles:
            return
        width = len(self.map.tiles[0])
        height = len(self.map.tiles)
        
        for x in range(width - 2, 0, -1):
            for y in range(height - 2, 0, -1):
                if self.map.tiles[y][x] == 1:
                    door_x = x * 32
                    door_y = (y - 1) * 32 - 16
                    self.exit_door = ExitDoor(door_x, door_y)
                    return
        
        self.exit_door = ExitDoor(700, 400)
    
    def _create_torch_traps_intelligent(self):
        if not self.map.tiles:
            return
        
        tile_size = 32
        tiles = self.map.tiles
        height = len(tiles)
        width = len(tiles[0]) if tiles else 0
        
        for y in range(height - 2, 0, -1):
            x = 0
            while x < width:
                if tiles[y][x] == 0 and y + 1 < height and tiles[y + 1][x] == 1:
                    gap_start = x
                    gap_width = 0
                    
                    while x < width and tiles[y][x] == 0 and y + 1 < height and tiles[y + 1][x] == 1:
                        gap_width += 1
                        x += 1
                    
                    if 2 <= gap_width <= 8:
                        trap_x = gap_start * tile_size
                        trap_width = gap_width * tile_size
                        trap_y = (y + 1) * tile_size
                        
                        trap = TorchTrap(trap_x, trap_width)
                        trap.position.y = trap_y - 20
                        self.torch_traps.append(trap)
                else:
                    x += 1
        
        if not self.torch_traps:
            trap = TorchTrap(32, 736)
            self.torch_traps.append(trap)
    
    def restart_current_level(self):
        self.player.lives -= 1
        self.ui.lives = self.player.lives
        
        if self.player.lives <= 0:
            self.is_game_over = True
            self.particles.emit_death(
                Vector2(self.player.dave.position.x + 16, self.player.dave.position.y + 16)
            )
        else:
            self.player.dave.position = pygame.Vector2(100, 400)
            self.player.dave.velocity = Vector2(0, 0)
            self.player.bullets = []
            self.particles.emit_death(
                Vector2(self.player.dave.position.x + 16, self.player.dave.position.y + 16)
            )
    
    def next_level(self):
        next_level_num = self.current_level + 1
        try:
            self.load_level(next_level_num)
        except Exception as e:
            self.load_level(1)
    
    def handle_input(self):
        keys_pressed = pygame.key.get_pressed()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.is_game_over = True
                return
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_j:
                    self.player.shoot()
                elif event.key == pygame.K_r:
                    self.load_level(self.current_level)
                elif event.key == pygame.K_ESCAPE:
                    self.is_game_over = True
        
        if keys_pressed[pygame.K_w] or keys_pressed[pygame.K_UP]:
            self.player.dave.jump()
        
        if keys_pressed[pygame.K_a] or keys_pressed[pygame.K_LEFT]:
            self.player.dave.set_move_left(True)
            self.player.facing_right = False
        else:
            self.player.dave.set_move_left(False)
        
        if keys_pressed[pygame.K_d] or keys_pressed[pygame.K_RIGHT]:
            self.player.dave.set_move_right(True)
            self.player.facing_right = True
        else:
            self.player.dave.set_move_right(False)
    
    def update(self):
        keys_pressed = pygame.key.get_pressed()
        
        self.player.update(self.map.tiles, keys_pressed)
        self.map.update()
        self.particles.update()
        
        for trap in self.torch_traps:
            trap.update()
        
        if self.exit_door:
            self.exit_door.update()
        
        player_rect = self.player.dave.get_rect()
        
        if self.exit_door and self.exit_door.check_collision(player_rect):
            self.next_level()
            return
        
        for trap in self.torch_traps:
            if trap.check_collision(player_rect):
                self.restart_current_level()
                return
        
        if self.player.dave.position.y > 600:
            self.restart_current_level()
            return
        
        for item in self.map.items:
            if not item.collected and player_rect.colliderect(item.get_rect()):
                item.on_collect(self.player)
                self.ui.score = self.player.score
                self.particles.emit_gem_collect(
                    Vector2(item.position.x + 16, item.position.y + 16)
                )
        
        for enemy in self.map.enemies:
            if enemy.alive and player_rect.colliderect(enemy.get_rect()):
                if self.player.dave.velocity.y > 0 and self.player.dave.position.y < enemy.position.y:
                    enemy.alive = False
                    self.player.score += 200
                    self.ui.score = self.player.score
                    self.player.dave.velocity.y = -10
                    self.particles.emit_death(Vector2(enemy.position.x + 16, enemy.position.y + 16))
                else:
                    self.restart_current_level()
                    return
        
        for bullet in self.player.bullets:
            if not bullet.alive:
                continue
            bullet_rect = bullet.get_rect()
            for enemy in self.map.enemies:
                if enemy.alive and bullet_rect.colliderect(enemy.get_rect()):
                    enemy.alive = False
                    bullet.alive = False
                    self.player.score += 200
                    self.ui.score = self.player.score
                    self.particles.emit_gem_collect(Vector2(enemy.position.x + 16, enemy.position.y + 16))
                    break
        
        self.ui.update()
    
    def render(self):
        self.screen.fill(self.bg_color)
        
        self._render_original_hud()
        
        game_offset_y = self.hud_height
        
        game_surface = pygame.Surface((800, 600 - self.hud_height))
        game_surface.fill((0, 0, 0))
        
        self.map.render(game_surface)
        
        for trap in self.torch_traps:
            trap.render(game_surface)
        
        if self.exit_door:
            self.exit_door.render(game_surface)
        
        self.particles.render(game_surface)
        
        self.player.render(game_surface)
        
        for bullet in self.player.bullets:
            if bullet.alive:
                bullet.render(game_surface)
        
        self.screen.blit(game_surface, (0, game_offset_y))
        
        if self.is_game_over:
            overlay = pygame.Surface((800, 600), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            self.screen.blit(overlay, (0, 0))
            
            font_big = pygame.font.Font(None, 74)
            text = font_big.render("GAME OVER", True, (255, 0, 0))
            text_rect = text.get_rect(center=(400, 300))
            self.screen.blit(text, text_rect)
            
            font_small = pygame.font.Font(None, 36)
            restart_text = font_small.render("Press R to Restart", True, (255, 255, 255))
            restart_rect = restart_text.get_rect(center=(400, 350))
            self.screen.blit(restart_text, restart_rect)
    
    def _render_original_hud(self):
        pygame.draw.rect(self.screen, (0, 0, 0), (0, 0, 800, self.hud_height))
        
        # SCORE（左侧，绿色像素风格）
        score_text = self.font.render(f"SCORE: {self.player.score:05d}", True, (0, 255, 0))
        self.screen.blit(score_text, (10, 8))
        
        # LEVEL（中间，绿色）
        level_text = self.font.render(f"LEVEL {self.current_level:02d}", True, (0, 255, 0))
        level_rect = level_text.get_rect(center=(400, 20))
        self.screen.blit(level_text, level_rect)
        
        # DAVES（右侧，生命图标）
        daves_text = self.font.render("DAVES: ", True, (0, 255, 0))
        self.screen.blit(daves_text, (600, 8))
        
        for i in range(self.player.lives):
            x = 680 + i * 35
            self._render_life_icon(x, 8)
    
    def _render_life_icon(self, x, y):
        # 原版风格生命图标
        pygame.draw.rect(self.screen, (255, 220, 180), (x, y, 24, 24))
        pygame.draw.rect(self.screen, (255, 0, 0), (x, y, 24, 8))
        pygame.draw.rect(self.screen, (255, 0, 0), (x + 20, y + 4, 8, 4))
        pygame.draw.rect(self.screen, (0, 0, 0), (x + 6, y + 12, 4, 4))
        pygame.draw.rect(self.screen, (0, 0, 0), (x + 14, y + 12, 4, 4))
        pygame.draw.rect(self.screen, (200, 100, 100), (x + 8, y + 18, 8, 2))
