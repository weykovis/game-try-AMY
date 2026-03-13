import pygame
from pygame.math import Vector2

class Dave:
    def __init__(self):
        self.position = Vector2(0, 0)
        self.velocity = Vector2(0, 0)
        self.width = 32
        self.height = 32
        self.move_speed = 5
        self.jump_strength = -12
        self.on_ground = False
        self.is_jumping = False
        
        # 输入状态 - 用于get_pressed()检测
        self.move_left_pressed = False
        self.move_right_pressed = False
        
        # 输入缓存系统 (Input Buffering)
        self.jump_buffered = False
        self.jump_buffer_timer = 0
        self.jump_buffer_duration = 100  # 100毫秒缓存窗口
        
        # 土狼时间 (Coyote Time)
        self.coyote_time_active = False
        self.coyote_time_timer = 0
        self.coyote_time_duration = 150  # 150毫秒土狼时间
        
        # 非线性跳跃控制
        self.jump_cut = False  # 是否已切断跳跃
        
        # 边缘修正参数
        self.corner_correction = 4  # 4像素边缘修正范围
    
    def update(self, tiles, keys_pressed):
        """
        更新物理状态 - 三步解耦：输入读取 -> 位移计算 -> 碰撞修正
        
        Args:
            tiles: 地图瓦片数据
            keys_pressed: pygame.key.get_pressed()返回的按键状态数组
        """
        # ========== 步骤1: 输入读取 ==========
        self._read_input(keys_pressed)
        
        # ========== 步骤2: 位移计算 ==========
        self._calculate_movement()
        
        # ========== 步骤3: 碰撞修正 ==========
        self._resolve_collisions(tiles)
    
    def _read_input(self, keys_pressed):
        """读取输入状态"""
        # 使用get_pressed()持续检测，而非事件队列
        self.move_left_pressed = keys_pressed[pygame.K_a] or keys_pressed[pygame.K_LEFT]
        self.move_right_pressed = keys_pressed[pygame.K_d] or keys_pressed[pygame.K_RIGHT]
        
        # 处理跳跃缓存
        if keys_pressed[pygame.K_SPACE] or keys_pressed[pygame.K_w] or keys_pressed[pygame.K_UP]:
            if not self.jump_buffered:
                self.jump_buffered = True
                self.jump_buffer_timer = pygame.time.get_ticks()
        
        # 检查缓存是否过期
        if self.jump_buffered:
            if pygame.time.get_ticks() - self.jump_buffer_timer > self.jump_buffer_duration:
                self.jump_buffered = False
    
    def _calculate_movement(self):
        """计算位移 - 水平移动和垂直跳跃"""
        # 水平移动 - 立即响应，无粘滞
        if self.move_left_pressed and self.move_right_pressed:
            # 同时按下时左右抵消
            self.velocity.x = 0
        elif self.move_left_pressed:
            self.velocity.x = -self.move_speed
        elif self.move_right_pressed:
            self.velocity.x = self.move_speed
        else:
            self.velocity.x = 0
        
        # 重力应用
        if not self.on_ground:
            self.velocity.y += 0.6
            if self.velocity.y > 10:
                self.velocity.y = 10
        
        # 跳跃触发判断（土狼时间 + 输入缓存）
        can_jump = self.on_ground or self.coyote_time_active
        if self.jump_buffered and can_jump and not self.is_jumping:
            self._execute_jump()
            self.jump_buffered = False
        
        # 非线性跳跃：如果跳跃键释放且仍在上升，速度减半
        if self.is_jumping and self.velocity.y < 0:
            if not (pygame.key.get_pressed()[pygame.K_SPACE] or 
                   pygame.key.get_pressed()[pygame.K_w] or 
                   pygame.key.get_pressed()[pygame.K_UP]):
                if not self.jump_cut:
                    self.velocity.y *= 0.5
                    self.jump_cut = True
    
    def _execute_jump(self):
        """执行跳跃"""
        self.velocity.y = self.jump_strength
        self.is_jumping = True
        self.on_ground = False
        self.jump_cut = False
        self.coyote_time_active = False
    
    def _resolve_collisions(self, tiles):
        """碰撞检测与修正 - 包含边缘修正"""
        tile_size = 32
        
        # 先进行水平移动和碰撞检测
        self.position.x += self.velocity.x
        self._resolve_horizontal_collisions(tiles, tile_size)
        
        # 再进行垂直移动和碰撞检测
        self.position.y += self.velocity.y
        was_on_ground = self.on_ground
        self.on_ground = False
        self._resolve_vertical_collisions(tiles, tile_size)
        
        # 土狼时间管理
        if was_on_ground and not self.on_ground and not self.is_jumping:
            # 刚离开地面，启动土狼时间
            self.coyote_time_active = True
            self.coyote_time_timer = pygame.time.get_ticks()
        
        if self.coyote_time_active:
            if pygame.time.get_ticks() - self.coyote_time_timer > self.coyote_time_duration:
                self.coyote_time_active = False
        
        # 边界限制
        if self.position.x < tile_size:
            self.position.x = tile_size
        if self.position.x > 800 - self.width - tile_size:
            self.position.x = 800 - self.width - tile_size
        if self.position.y > 600:
            self.position.y = 600
    
    def _resolve_horizontal_collisions(self, tiles, tile_size):
        """解决水平方向碰撞"""
        player_rect = pygame.Rect(self.position.x, self.position.y, self.width, self.height)
        
        for y, row in enumerate(tiles):
            for x, tile in enumerate(row):
                if tile == 1:
                    tile_rect = pygame.Rect(x * tile_size, y * tile_size, tile_size, tile_size)
                    
                    if player_rect.colliderect(tile_rect):
                        if self.velocity.x > 0:
                            self.position.x = tile_rect.left - self.width
                        elif self.velocity.x < 0:
                            self.position.x = tile_rect.right
                        self.velocity.x = 0
                        return
    
    def _resolve_vertical_collisions(self, tiles, tile_size):
        """解决垂直方向碰撞 - 包含边缘修正"""
        player_rect = pygame.Rect(self.position.x, self.position.y, self.width, self.height)
        
        for y, row in enumerate(tiles):
            for x, tile in enumerate(row):
                if tile == 1:
                    tile_rect = pygame.Rect(x * tile_size, y * tile_size, tile_size, tile_size)
                    
                    if player_rect.colliderect(tile_rect):
                        # 检测是否是边缘碰撞（用于边缘修正）
                        overlap_left = player_rect.right - tile_rect.left
                        overlap_right = tile_rect.right - player_rect.left
                        overlap_top = player_rect.bottom - tile_rect.top
                        overlap_bottom = tile_rect.bottom - player_rect.top
                        
                        # 如果是从下方碰撞（头部撞平台）
                        if self.velocity.y < 0 and overlap_bottom < self.corner_correction:
                            # 边缘修正：尝试微调X位置
                            if self._try_corner_correction(tiles, tile_size, x, y):
                                return
                        
                        # 标准垂直碰撞解决
                        if self.velocity.y > 0:
                            self.position.y = tile_rect.top - self.height
                            self.on_ground = True
                            self.is_jumping = False
                        elif self.velocity.y < 0:
                            self.position.y = tile_rect.bottom
                        
                        self.velocity.y = 0
                        return
    
    def _try_corner_correction(self, tiles, tile_size, tile_x, tile_y):
        """
        边缘修正：当头部碰到平台边缘时，尝试微调X位置
        返回是否成功修正
        """
        # 尝试向左微调
        test_x = self.position.x - self.corner_correction
        test_rect = pygame.Rect(test_x, self.position.y, self.width, self.height)
        tile_rect = pygame.Rect(tile_x * tile_size, tile_y * tile_size, tile_size, tile_size)
        
        if not test_rect.colliderect(tile_rect):
            # 检查新位置是否合法（不与其他瓦片碰撞）
            if self._is_position_valid(test_x, self.position.y, tiles, tile_size):
                self.position.x = test_x
                return True
        
        # 尝试向右微调
        test_x = self.position.x + self.corner_correction
        test_rect = pygame.Rect(test_x, self.position.y, self.width, self.height)
        
        if not test_rect.colliderect(tile_rect):
            if self._is_position_valid(test_x, self.position.y, tiles, tile_size):
                self.position.x = test_x
                return True
        
        return False
    
    def _is_position_valid(self, x, y, tiles, tile_size):
        """检查位置是否不与任何瓦片碰撞"""
        test_rect = pygame.Rect(x, y, self.width, self.height)
        
        for row_y, row in enumerate(tiles):
            for col_x, tile in enumerate(row):
                if tile == 1:
                    tile_rect = pygame.Rect(col_x * tile_size, row_y * tile_size, tile_size, tile_size)
                    if test_rect.colliderect(tile_rect):
                        return False
        return True
    
    def set_move_left(self, pressed):
        """设置左移状态"""
        self.move_left_pressed = pressed
    
    def set_move_right(self, pressed):
        """设置右移状态"""
        self.move_right_pressed = pressed
    
    def jump(self):
        """触发跳跃 - 使用输入缓存和土狼时间"""
        # 设置跳跃缓存
        if not self.jump_buffered:
            self.jump_buffered = True
            self.jump_buffer_timer = pygame.time.get_ticks()
    
    def get_rect(self):
        return pygame.Rect(self.position.x, self.position.y, self.width, self.height)
