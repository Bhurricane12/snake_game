"""Main game loop, rendering, and score."""

import pygame
from .config import (
    CELL_SIZE,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    BACKGROUND,
    GRID_LINE,
    SNAKE_HEAD,
    SNAKE_BODY,
    FOOD,
    SCORE_TEXT,
    GAME_OVER_TEXT,
    FPS,
    GRID_WIDTH,
    GRID_HEIGHT,
)
from .snake import Snake
from .food import Food


def run():
    """Run the game until the window is closed."""
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Snake")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)
    big_font = pygame.font.Font(None, 56)

    snake = Snake()
    food = Food(snake.body)
    score = 0
    game_over = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN:
                if game_over:
                    if event.key == pygame.K_SPACE:
                        snake.reset()
                        food.respawn(snake.body)
                        score = 0
                        game_over = False
                else:
                    if event.key == pygame.K_UP:
                        snake.set_direction(0, -1)
                    elif event.key == pygame.K_DOWN:
                        snake.set_direction(0, 1)
                    elif event.key == pygame.K_LEFT:
                        snake.set_direction(-1, 0)
                    elif event.key == pygame.K_RIGHT:
                        snake.set_direction(1, 0)

        if not game_over:
            dx, dy = snake.direction
            next_head = (snake.head[0] + dx, snake.head[1] + dy)
            ate_food = next_head == food.position
            snake.move(grow=ate_food)
            if ate_food:
                score += 10
                food.respawn(snake.body)
            if snake.hit_wall() or snake.hit_self():
                game_over = True

        # Draw
        screen.fill(BACKGROUND)
        for x in range(0, SCREEN_WIDTH + 1, CELL_SIZE):
            pygame.draw.line(screen, GRID_LINE, (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT + 1, CELL_SIZE):
            pygame.draw.line(screen, GRID_LINE, (0, y), (SCREEN_WIDTH, y))

        for i, (gx, gy) in enumerate(snake.body):
            rect = pygame.Rect(gx * CELL_SIZE + 1, gy * CELL_SIZE + 1, CELL_SIZE - 2, CELL_SIZE - 2)
            color = SNAKE_HEAD if i == 0 else SNAKE_BODY
            pygame.draw.rect(screen, color, rect)

        fx, fy = food.position
        food_rect = pygame.Rect(fx * CELL_SIZE + 2, fy * CELL_SIZE + 2, CELL_SIZE - 4, CELL_SIZE - 4)
        pygame.draw.rect(screen, FOOD, food_rect)

        score_surface = font.render(f"Score: {score}", True, SCORE_TEXT)
        screen.blit(score_surface, (10, 10))

        if game_over:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            overlay.set_alpha(180)
            overlay.fill((0, 0, 0))
            screen.blit(overlay, (0, 0))
            msg = big_font.render("Game Over", True, GAME_OVER_TEXT)
            msg_rect = msg.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))
            screen.blit(msg, msg_rect)
            restart = font.render("Press SPACE to play again", True, SCORE_TEXT)
            restart_rect = restart.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
            screen.blit(restart, restart_rect)
            final = font.render(f"Final score: {score}", True, SCORE_TEXT)
            final_rect = final.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
            screen.blit(final, final_rect)

        pygame.display.flip()
        clock.tick(FPS)
