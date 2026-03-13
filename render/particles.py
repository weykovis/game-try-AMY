import pygame

class Particle:
    def __init__(self, position, velocity, color, lifetime):
        self.position = pygame.Vector2(position)
        self.velocity = pygame.Vector2(velocity)
        self.color = color
        self.lifetime = lifetime
        self.alive = True
    
    def update(self):
        self.position += self.velocity
        self.lifetime -= 1
        if self.lifetime <= 0:
            self.alive = False
    
    def render(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.position.x), int(self.position.y)), 2)

class ParticleSystem:
    def __init__(self):
        self.particles = []
    
    def add_particle(self, position, velocity, color, lifetime):
        self.particles.append(Particle(position, velocity, color, lifetime))
    
    def update(self):
        for particle in self.particles:
            particle.update()
        # 移除死亡的粒子
        self.particles = [p for p in self.particles if p.alive]
    
    def render(self, screen):
        for particle in self.particles:
            particle.render(screen)