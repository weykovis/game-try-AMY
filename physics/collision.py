import pygame

def aabb_sweep(object1, object2, velocity):
    # AABB扫掠碰撞检测
    # 返回碰撞时间和碰撞方向
    # 简化版本，实际项目中需要更复杂的实现
    pass

def check_collision(rect1, rect2):
    # 简单的AABB碰撞检测
    return rect1.colliderect(rect2)