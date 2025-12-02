import pygame
import sys

pygame.init()

# --- SETTINGS ---
WIDTH, HEIGHT = 600, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pastel Brick Breaker")

clock = pygame.time.Clock()

# --- COLORS ---
BG_COLOR = (245, 235, 255)
BUTTON_COLOR = (220, 200, 255)
BUTTON_HOVER = (200, 180, 255)
TEXT_COLOR = (130, 100, 150)

PADDLE_COLOR = (180, 210, 255)
BALL_COLOR = (255, 180, 200)
BRICK_COLORS = [
    (255, 200, 200),
    (255, 220, 180),
    (255, 255, 200),
    (200, 250, 200),
    (200, 230, 255)
]

# --- GAME ELEMENTS ---
paddle_width, paddle_height = 100, 12
paddle_x = WIDTH // 2 - paddle_width // 2
paddle_y = HEIGHT - 40
paddle_speed = 6

ball_radius = 10
ball_x = WIDTH // 2
ball_y = HEIGHT // 2
ball_dx = 4
ball_dy = -4

lives = 3

# --- BRICKS ---
bricks = []
brick_rows = 5
brick_cols = 8
brick_width = WIDTH // brick_cols - 10
brick_height = 25

def reset_bricks():
    bricks.clear()
    for row in range(brick_rows):
        for col in range(brick_cols):
            x = col * (brick_width + 5) + 10
            y = row * (brick_height + 5) + 40
            bricks.append(pygame.Rect(x, y, brick_width, brick_height))

reset_bricks()

# Game States
MENU = 0
PLAYING = 1
GAME_OVER = 2

game_state = MENU


# --- DRAW TEXT ---
def draw_text(text, size, color, x, y, center=True):
    font = pygame.font.SysFont("Arial", size)
    rendered = font.render(text, True, color)
    rect = rendered.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(rendered, rect)


# --- MAIN MENU ---
def draw_menu():
    screen.fill(BG_COLOR)
    draw_text("PASTEL BRICK BREAKER", 42, TEXT_COLOR, WIDTH//2, 120)

    mx, my = pygame.mouse.get_pos()

    # Start Button
    start_rect = pygame.Rect(WIDTH//2 - 120, 220, 240, 55)
    pygame.draw.rect(screen, BUTTON_HOVER if start_rect.collidepoint(mx, my) else BUTTON_COLOR,
                     start_rect, border_radius=12)
    draw_text("Start Game", 28, TEXT_COLOR, WIDTH//2, 247)

    # Exit Button
    exit_rect = pygame.Rect(WIDTH//2 - 120, 300, 240, 55)
    pygame.draw.rect(screen, BUTTON_HOVER if exit_rect.collidepoint(mx, my) else BUTTON_COLOR,
                     exit_rect, border_radius=12)
    draw_text("Exit", 28, TEXT_COLOR, WIDTH//2, 327)

    return start_rect, exit_rect


# ---------------- GAME LOOP ----------------
while True:
    screen.fill(BG_COLOR)
    mx, my = pygame.mouse.get_pos()

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Mouse click
        if event.type == pygame.MOUSEBUTTONDOWN:
            if game_state == MENU:
                start_btn, exit_btn = draw_menu()
                if start_btn.collidepoint(mx, my):
                    # Reset game variables
                    lives = 3
                    ball_x, ball_y = WIDTH // 2, HEIGHT // 2
                    ball_dx, ball_dy = 4, -4
                    paddle_x = WIDTH // 2 - paddle_width // 2
                    reset_bricks()
                    game_state = PLAYING
                if exit_btn.collidepoint(mx, my):
                    pygame.quit()
                    sys.exit()

    # -------- MENU SCREEN --------
    if game_state == MENU:
        draw_menu()

    # -------- GAMEPLAY --------
    elif game_state == PLAYING:

        keys = pygame.key.get_pressed()

        # Paddle movement
        if keys[pygame.K_LEFT] and paddle_x > 0:
            paddle_x -= paddle_speed
        if keys[pygame.K_RIGHT] and paddle_x < WIDTH - paddle_width:
            paddle_x += paddle_speed

        # Move ball
        ball_x += ball_dx
        ball_y += ball_dy

        # Wall collision
        if ball_x - ball_radius <= 0 or ball_x + ball_radius >= WIDTH:
            ball_dx *= -1
        if ball_y - ball_radius <= 0:
            ball_dy *= -1

        # Paddle collision
        paddle_rect = pygame.Rect(paddle_x, paddle_y, paddle_width, paddle_height)
        if paddle_rect.collidepoint(ball_x, ball_y + ball_radius):
            ball_dy *= -1

        # Brick collision
        for brick in bricks[:]:
            if brick.collidepoint(ball_x, ball_y):
                bricks.remove(brick)
                ball_dy *= -1
                break

        # Ball falls
        if ball_y > HEIGHT:
            lives -= 1
            if lives > 0:
                ball_x = WIDTH//2
                ball_y = HEIGHT//2
                ball_dx, ball_dy = 4, -4
                paddle_x = WIDTH//2 - paddle_width//2
            else:
                game_state = GAME_OVER

        # Draw paddle & ball
        pygame.draw.rect(screen, PADDLE_COLOR, paddle_rect)
        pygame.draw.circle(screen, BALL_COLOR, (int(ball_x), int(ball_y)), ball_radius)

        # Draw bricks
        for i, brick in enumerate(bricks):
            pygame.draw.rect(screen, BRICK_COLORS[i % len(BRICK_COLORS)], brick)

        # Lives
        draw_text(f"Lives: {lives}", 24, TEXT_COLOR, 10, 10, center=False)

    # -------- GAME OVER --------
    elif game_state == GAME_OVER:
        draw_text("GAME OVER", 48, (255, 120, 140), WIDTH//2, HEIGHT//2 - 40)
        draw_text("Click anywhere to return to Menu", 24, TEXT_COLOR, WIDTH//2, HEIGHT//2 + 10)

        if pygame.mouse.get_pressed()[0]:
            game_state = MENU

    pygame.display.flip()
    clock.tick(60)




