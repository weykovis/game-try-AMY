import pygame
from core.game import Game

def main():
    pygame.init()
    game = Game()
    clock = pygame.time.Clock()
    running = True
    
    while running:
        # 处理输入
        game.handle_input()
        
        # 如果游戏结束标志被设置，进入游戏结束循环
        if game.is_game_over:
            # 游戏结束循环 - 等待玩家选择
            result = game_over_screen(game, clock)
            if result == "restart":
                # 重新开始游戏
                game = Game()
            elif result == "quit":
                running = False
        else:
            # 正常游戏更新
            game.update()
            game.render()
            clock.tick(60)
    
    pygame.quit()

def game_over_screen(game, clock):
    """游戏结束画面 - 显示按钮等待玩家选择"""
    font_big = pygame.font.Font(None, 74)
    font_medium = pygame.font.Font(None, 48)
    font_small = pygame.font.Font(None, 36)
    
    # 按钮配置
    button_width = 250
    button_height = 60
    button_spacing = 30
    
    # 按钮位置（居中）
    restart_rect = pygame.Rect(
        (800 - button_width) // 2,
        320,
        button_width,
        button_height
    )
    exit_rect = pygame.Rect(
        (800 - button_width) // 2,
        320 + button_height + button_spacing,
        button_width,
        button_height
    )
    
    waiting = True
    while waiting:
        mouse_pos = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "quit"
                if event.key == pygame.K_r:
                    return "restart"
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # 左键点击
                    if restart_rect.collidepoint(mouse_pos):
                        return "restart"
                    if exit_rect.collidepoint(mouse_pos):
                        return "quit"
        
        # 绘制游戏结束画面
        # 半透明黑色遮罩
        overlay = pygame.Surface((800, 600), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        game.screen.blit(overlay, (0, 0))
        
        # 游戏结束文字
        text = font_big.render("GAME OVER", True, (233, 69, 96))
        text_rect = text.get_rect(center=(400, 180))
        game.screen.blit(text, text_rect)
        
        # 显示最终分数
        score_text = font_medium.render(f"Final Score: {game.player.score}", True, (255, 215, 0))
        score_rect = score_text.get_rect(center=(400, 250))
        game.screen.blit(score_text, score_rect)
        
        # 检查鼠标悬停
        restart_hover = restart_rect.collidepoint(mouse_pos)
        exit_hover = exit_rect.collidepoint(mouse_pos)
        
        # 绘制重新开始按钮
        restart_color = (100, 200, 100) if restart_hover else (80, 160, 80)
        pygame.draw.rect(game.screen, restart_color, restart_rect, border_radius=10)
        pygame.draw.rect(game.screen, (255, 255, 255), restart_rect, 3, border_radius=10)
        restart_text = font_small.render("RESTART (R)", True, (255, 255, 255))
        restart_text_rect = restart_text.get_rect(center=restart_rect.center)
        game.screen.blit(restart_text, restart_text_rect)
        
        # 绘制退出按钮
        exit_color = (200, 100, 100) if exit_hover else (160, 80, 80)
        pygame.draw.rect(game.screen, exit_color, exit_rect, border_radius=10)
        pygame.draw.rect(game.screen, (255, 255, 255), exit_rect, 3, border_radius=10)
        exit_text = font_small.render("EXIT (ESC)", True, (255, 255, 255))
        exit_text_rect = exit_text.get_rect(center=exit_rect.center)
        game.screen.blit(exit_text, exit_text_rect)
        
        # 绘制提示文字
        hint_text = font_small.render("Click button or press key", True, (150, 150, 150))
        hint_rect = hint_text.get_rect(center=(400, 480))
        game.screen.blit(hint_text, hint_rect)
        
        pygame.display.flip()
        clock.tick(60)
    
    return "quit"

if __name__ == "__main__":
    main()
