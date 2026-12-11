import pygame
import random
pygame.init()
font = pygame.font.Font(None, 36)
score = 0
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")
clock = pygame.time.Clock()
paddle = pygame.Rect(350, 550, 100, 20)    # x, y, width, height
ball = pygame.Rect(random.randint(0, WIDTH - 30), 0, 30, 30)
ball_speed = 5
game_over = False
running = True
while running:
    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    # UPDATE
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        paddle.x -= 8
    if keys[pygame.K_RIGHT]:
        paddle.x += 8
    paddle.clamp_ip(screen.get_rect())     # stay inside the window
    ball.y += ball_speed

    if paddle.colliderect(ball):
        score += 1
        ball.topleft = (random.randint(0, WIDTH - 30), 0)

    if ball.top > HEIGHT:
        game_over = True
    # DRAW
    
    screen.fill((20, 20, 35))
    pygame.draw.rect(screen, (0, 200, 255), paddle, border_radius=6)
    pygame.draw.ellipse(screen, (255, 200, 0), ball)
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))
    if game_over:
        over_text = font.render("GAME OVER!", True, (255, 0, 0))
        screen.blit(over_text, (WIDTH // 2 - 100, HEIGHT // 2))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()