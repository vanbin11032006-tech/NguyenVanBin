import pygame
import random
import sys

# Khởi tạo pygame
pygame.init()

# Kích thước màn hình
WIDTH, HEIGHT = 400, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

# Màu sắc
WHITE = (255, 255, 255)
BLUE = (0, 150, 255)
GREEN = (0, 255, 0)

# Chim
BIRD_WIDTH, BIRD_HEIGHT = 40, 30
bird_x = 50
bird_y = HEIGHT // 2
bird_vel = 0
GRAVITY = 0.5
JUMP = -8

# Ống
PIPE_WIDTH = 60
PIPE_GAP = 150
pipe_x = WIDTH
pipe_height = random.randint(100, HEIGHT - PIPE_GAP - 100)

score = 0
font = pygame.font.SysFont(None, 40)

clock = pygame.time.Clock()

running = True
while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_vel = JUMP

    # Chim bay
    bird_vel += GRAVITY
    bird_y += bird_vel

    # Ống di chuyển
    pipe_x -= 3
    if pipe_x < -PIPE_WIDTH:
        pipe_x = WIDTH
        pipe_height = random.randint(100, HEIGHT - PIPE_GAP - 100)
        score += 1

    # Va chạm
    bird_rect = pygame.Rect(bird_x, bird_y, BIRD_WIDTH, BIRD_HEIGHT)
    pipe_rect_top = pygame.Rect(pipe_x, 0, PIPE_WIDTH, pipe_height)
    pipe_rect_bottom = pygame.Rect(pipe_x, pipe_height + PIPE_GAP, PIPE_WIDTH, HEIGHT - pipe_height - PIPE_GAP)
    if bird_rect.colliderect(pipe_rect_top) or bird_rect.colliderect(pipe_rect_bottom) or bird_y < 0 or bird_y > HEIGHT:
        running = False

    # Vẽ màn hình
    SCREEN.fill(BLUE)
    pygame.draw.rect(SCREEN, GREEN, pipe_rect_top)
    pygame.draw.rect(SCREEN, GREEN, pipe_rect_bottom)
    pygame.draw.rect(SCREEN, WHITE, bird_rect)
    score_text = font.render(f"Score: {score}", True, WHITE)
    SCREEN.blit(score_text, (10, 10))
    pygame.display.flip()

pygame.quit()
sys.exit()