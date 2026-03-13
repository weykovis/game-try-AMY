---
name: "pygame-game-dev"
description: "Provides guidance for Pygame 2D platformer game development. Invoke when user needs help with game architecture, physics systems, entity management, or level design in this project."
---

# Pygame Game Development Skill

This skill provides comprehensive guidance for developing 2D platformer games using Pygame, based on the "Dangerous Dave" project structure.

## Project Architecture

### Directory Structure
```
game-project/
├── main.py              # Game entry point
├── core/
│   └── game.py          # Main Game class
├── entities/            # Game entities
│   ├── player.py        # Player character
│   ├── enemy.py         # Enemies
│   ├── bullet.py        # Projectiles
│   ├── item.py          # Collectible items
│   ├── exit_door.py     # Level exit
│   └── torch_trap.py    # Traps
├── map/                 # Map system
│   ├── loader.py        # Level loading
│   └── autotile.py      # Auto-tiling system
├── physics/             # Physics engine
│   ├── dave.py          # Player physics
│   └── collision.py     # Collision detection
├── render/              # Rendering systems
│   ├── lighting.py      # Lighting effects
│   ├── particles.py     # Particle effects
│   └── pipeline.py      # Render pipeline
├── ui/                  # User interface
│   ├── hud.py           # HUD display
│   └── minimap.py       # Minimap
└── assets/
    └── levels/          # Level JSON files
```

## Core Concepts

### 1. Game Loop Pattern
Every game follows this pattern:
```python
def main():
    pygame.init()
    game = Game()
    clock = pygame.time.Clock()
    
    while running:
        game.handle_input()  # Process input
        game.update()        # Update game state
        game.render()        # Render graphics
        clock.tick(60)       # Limit to 60 FPS
```

### 2. Entity Class Pattern
All game entities follow this structure:
```python
class Entity:
    def __init__(self, position):
        self.position = Vector2(position)
        self.velocity = Vector2(0, 0)
        self.width = 32
        self.height = 32
        self.alive = True
    
    def update(self, tiles):
        """Update entity state (no rendering)"""
        pass
    
    def render(self, screen):
        """Render entity (no state changes)"""
        pass
    
    def get_rect(self):
        """Return collision rectangle"""
        return pygame.Rect(self.position.x, self.position.y, 
                          self.width, self.height)
```

### 3. Physics System
The physics engine uses a three-step process:

```python
def update(self, tiles, keys_pressed):
    # Step 1: Read input
    self._read_input(keys_pressed)
    
    # Step 2: Calculate movement
    self._calculate_movement()
    
    # Step 3: Resolve collisions
    self._resolve_collisions(tiles)
```

#### Input Buffering
```python
# Buffer jump input for 100ms
if keys_pressed[pygame.K_SPACE]:
    if not self.jump_buffered:
        self.jump_buffered = True
        self.jump_buffer_timer = pygame.time.get_ticks()

# Check if still within buffer window
if self.jump_buffered:
    if pygame.time.get_ticks() - self.jump_buffer_timer < 100:
        # Allow jump even if detected late
```

#### Coyote Time
```python
# Allow jumping for 150ms after leaving ground
if was_on_ground and not self.on_ground:
    self.coyote_time_active = True
    self.coyote_time_timer = pygame.time.get_ticks()

if self.coyote_time_active:
    if pygame.time.get_ticks() - self.coyote_time_timer < 150:
        # Still can jump!
```

### 4. Collision Detection
Always separate X and Y axis detection:

```python
# First: Horizontal movement and collision
self.position.x += self.velocity.x
self._resolve_horizontal_collisions(tiles)

# Second: Vertical movement and collision
self.position.y += self.velocity.y
self._resolve_vertical_collisions(tiles)
```

### 5. Level Loading with JSON
```python
# Level file: assets/levels/level1.json
{
  "tiles": [
    [1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1]
  ],
  "enemies": [
    {"x": 300, "y": 416}
  ],
  "items": [
    {"x": 200, "y": 380, "type": "gem"}
  ]
}

# Loading code
import json

class MapLoader:
    def load_level(self, level_path):
        with open(level_path, 'r', encoding='utf-8') as f:
            level_data = json.load(f)
        return level_data
```

## Best Practices

### 1. Modular Design
- Each class in its own file
- Group related classes in folders (entities/, physics/, ui/)
- Use imports to connect modules

### 2. Update/Render Separation
- `update()` should only change state
- `render()` should only draw graphics
- Never mix state changes with rendering

### 3. Input Handling
- Use `pygame.key.get_pressed()` for continuous input (movement)
- Use `pygame.event.get()` for one-time actions (shooting)
- Implement input buffering for better feel

### 4. Game State Management
```python
class Game:
    def __init__(self):
        self.is_game_over = False
        self.current_level = 1
        self.player = Player()
        self.map = Map()
    
    def restart_current_level(self):
        self.player.lives -= 1
        if self.player.lives <= 0:
            self.is_game_over = True
        else:
            self.load_level(self.current_level)
    
    def next_level(self):
        self.current_level += 1
        self.load_level(self.current_level)
```

### 5. Entity Management
```python
# Store entities in lists
self.enemies = []
self.items = []
self.bullets = []

# Update all entities
for enemy in self.enemies:
    enemy.update(tiles)

# Remove dead entities
self.bullets = [b for b in self.bullets if b.alive]
```

## Common Patterns

### Bullet System
```python
class Bullet:
    def __init__(self, x, y, direction):
        self.position = Vector2(x, y)
        self.velocity = Vector2(direction * 10, 0)
        self.alive = True
    
    def update(self, tiles):
        self.position += self.velocity
        
        # Check wall collision
        if self._check_wall_collision(tiles):
            self.alive = False
        
        # Check screen bounds
        if self.position.x < 0 or self.position.x > 800:
            self.alive = False
```

### Item Collection
```python
class Item:
    def __init__(self, x, y, item_type):
        self.position = Vector2(x, y)
        self.type = item_type
        self.collected = False
    
    def on_collect(self, player):
        if not self.collected:
            self.collected = True
            
            if self.type == 'gem':
                player.score += 100
            elif self.type == 'key':
                player.keys += 1
```

### HUD Display
```python
class HUD:
    def __init__(self):
        self.font = pygame.font.Font(None, 36)
        self.score = 0
        self.lives = 3
    
    def render(self, screen):
        score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
        screen.blit(score_text, (20, 20))
        
        lives_text = self.font.render(f"Lives: {self.lives}", True, (255, 100, 100))
        screen.blit(lives_text, (20, 50))
```

## Performance Tips

1. **Use dirty rectangles** - Only redraw changed areas
2. **Limit collision checks** - Don't check every entity against every tile
3. **Object pooling** - Reuse bullets instead of creating/destroying
4. **Frame rate limiting** - Always use `clock.tick(60)`

## Debugging

```python
# Show collision boxes
pygame.draw.rect(screen, (255, 0, 0), entity.get_rect(), 1)

# Print debug info
print(f"Position: {self.position}, Velocity: {self.velocity}")

# Slow motion for testing
clock.tick(10)  # Instead of 60
```

## Resources

- Pygame Documentation: https://www.pygame.org/docs/
- Vector2 Math: https://www.pygame.org/docs/ref/math.html
- Rect Collision: https://www.pygame.org/docs/ref/rect.html
