import pygame
from render.lighting import Lighting
from render.particles import ParticleSystem
from render.parallax import Parallax

class Renderer:
    def __init__(self):
        self.lighting = Lighting()
        self.particles = ParticleSystem()
        self.parallax = Parallax()
    
    def render(self, screen, player, map, ui):
        # 清空屏幕
        screen.fill((50, 50, 100))
        
        # 渲染背景
        self.parallax.render(screen, player.dave.position)
        
        # 渲染地图（包含敌人和物品）
        map.render(screen)
        
        # 渲染玩家
        player.render(screen)
        
        # 渲染UI
        ui.render(screen)