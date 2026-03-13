import json
import pygame
from entities.enemy import Enemy
from entities.item import Item
from map.autotile import AutoTileSystem

class MapLoader:
    def load_level(self, level_path):
        with open(level_path, 'r', encoding='utf-8') as f:
            level_data = json.load(f)
        return level_data

class Map:
    def __init__(self):
        self.loader = MapLoader()
        self.tiles = []
        self.objects = []
        self.enemies = []
        self.items = []
        self.autotile = AutoTileSystem()
    
    def load(self, level_path):
        try:
            level_data = self.loader.load_level(level_path)
            self.tiles = level_data.get('tiles', [])
            self.objects = level_data.get('objects', [])
            
            self.enemies = []
            for enemy_data in level_data.get('enemies', []):
                enemy = Enemy((enemy_data['x'], enemy_data['y']))
                self.enemies.append(enemy)
            
            self.items = []
            for item_data in level_data.get('items', []):
                item = Item((item_data['x'], item_data['y']), item_data['type'])
                self.items.append(item)
                
        except Exception as e:
            print(f"加载关卡失败: {e}")
            # 创建默认关卡数据
            self.tiles = [
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
            ]
            self.objects = []
            self.enemies = [
                Enemy((400, 384)),
                Enemy((600, 384))
            ]
            self.items = [
                Item((150, 350), 'gem'),
                Item((250, 350), 'gem'),
                Item((450, 320), 'gem'),
                Item((550, 320), 'key'),
                Item((700, 350), 'trophy')
            ]
    
    def load_level2(self):
        """加载第二关 - 四层阶梯式平台，高度刚好可跳"""
        # 阶梯高度设计：每层2行（64像素），角色跳跃高度约70-80像素，刚好可以跳上去
        self.tiles = [
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
        ]
        
        # 四层阶梯设计（每层高度2行=64像素，刚好可以跳上去）
        # 第一层（地面）：第14行
        # 第二层：第12行（从地面跳上去）
        # 第三层：第10行（从第二层跳上去）
        # 第四层：第8行（从第三层跳上去）
        # 顶层：第5行（从第四层跳上去）
        
        # 左侧阶梯
        for i in range(3):
            for j in range(3):
                self.tiles[12-i*2][2+i*3+j] = 1
        
        # 中间平台（连接左右）
        for i in range(4):
            self.tiles[10][10+i] = 1
        
        # 右侧阶梯
        for i in range(3):
            for j in range(3):
                self.tiles[12-i*2][18-i*3+j] = 1
        
        # 顶层平台
        for i in range(6):
            self.tiles[5][8+i] = 1
        
        self.objects = []
        
        # 敌人（分布在各层）
        self.enemies = [
            Enemy((200, 352)),  # 第二层
            Enemy((400, 288)),  # 第三层
            Enemy((600, 352))   # 第二层
        ]
        
        # 宝石（分布在各层）
        self.items = [
            # 第一层（地面）
            Item((100, 380), 'gem'),
            Item((300, 380), 'ruby'),
            # 第二层
            Item((200, 316), 'emerald'),
            Item((400, 316), 'sapphire'),
            # 第三层
            Item((300, 252), 'diamond'),
            # 第四层
            Item((500, 188), 'gem'),
            # 顶层
            Item((450, 92), 'trophy')
        ]
    
    def load_level3(self):
        """加载第三关 - 4层64像素高阶梯"""
        try:
            level_data = self.loader.load_level("assets/levels/level3.json")
            self.tiles = level_data.get('tiles', [])
            
            # 创建4层阶梯（每层2行=64像素）
            # 第4层（顶层）- 第5行
            for x in range(8, 14):
                self.tiles[5][x] = 1
            
            # 第3层 - 第7行
            for x in range(6, 12):
                self.tiles[7][x] = 1
            
            # 第2层 - 第9行
            for x in range(4, 10):
                self.tiles[9][x] = 1
            
            # 第1层（地面）- 第11行
            for x in range(2, 8):
                self.tiles[11][x] = 1
            
            # 右侧出口平台
            for x in range(18, 23):
                self.tiles[11][x] = 1
            
            self.objects = []
            
            # 敌人
            self.enemies = [
                Enemy((300, 320)),  # 第2层
                Enemy((500, 256)),  # 第3层
                Enemy((400, 192))   # 第4层
            ]
            
            # 物品
            self.items = [
                Item((100, 380), 'gem'),      # 地面
                Item((200, 316), 'ruby'),     # 第1层
                Item((350, 252), 'emerald'),  # 第2层
                Item((500, 188), 'sapphire'), # 第3层
                Item((400, 92), 'trophy')     # 顶层
            ]
            
            print("[Map] 成功加载第3关 - 4层阶梯")
            
        except Exception as e:
            print(f"[Map] 加载第3关失败: {e}，使用默认数据")
            # 使用默认的4层阶梯
            self.tiles = [
                [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
            ]
            self.objects = []
            self.enemies = [
                Enemy((300, 320)),
                Enemy((500, 256)),
                Enemy((400, 192))
            ]
            self.items = [
                Item((100, 380), 'gem'),
                Item((200, 316), 'ruby'),
                Item((350, 252), 'emerald'),
                Item((500, 188), 'sapphire'),
                Item((400, 92), 'trophy')
            ]
    
    def update(self):
        for enemy in self.enemies:
            enemy.update(self.tiles)
        
        for item in self.items:
            item.update()
    
    def render(self, screen):
        """使用智能平铺系统渲染地图 - 添加描边增强对比度"""
        tile_size = 32
        
        for y, row in enumerate(self.tiles):
            for x, tile in enumerate(row):
                if tile == 1:
                    # 获取瓦片变体类型
                    variant = self.autotile.get_tile_variant(self.tiles, x, y)
                    # 使用智能平铺渲染
                    self.autotile.render_tile(screen, x, y, variant)
                    
                    # 添加1像素暗色描边增强对比度
                    rect = pygame.Rect(x * tile_size, y * tile_size, tile_size, tile_size)
                    pygame.draw.rect(screen, (60, 40, 20), rect, 1)  # 深棕色描边
        
        # 绘制敌人和物品（在瓦片之上）
        for enemy in self.enemies:
            enemy.render(screen)
        
        for item in self.items:
            item.render(screen)