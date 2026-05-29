import pygame
import random

# Initialize
pygame.init()

# Screen
WIDTH = 1000
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Car Simulation Project")

clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
GRAY = (70, 70, 70)
GREEN = (40, 170, 70)
BLUE = (50, 150, 255)
YELLOW = (255, 220, 0)
RED = (255, 60, 60)

# Road line positions
line_y = 0

# Car variables
car_x = WIDTH // 2 - 40
car_y = HEIGHT - 170
car_speed = 7

# Enemy cars
enemy_cars = []

for i in range(5):

    x = random.randint(250, 700)

    y = random.randint(-600, -100)

    speed = random.randint(5, 10)

    enemy_cars.append([x, y, speed])

# Font
font = pygame.font.SysFont("Arial", 28)

# Score
score = 0

# Main loop
running = True

while running:

    clock.tick(60)

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # Key press
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        car_x -= car_speed

    if keys[pygame.K_RIGHT]:
        car_x += car_speed

    # Road boundary
    if car_x < 220:
        car_x = 220

    if car_x > 720:
        car_x = 720

    # Background
    screen.fill(GREEN)

    # Road
    pygame.draw.rect(screen, GRAY, (200, 0, 600, HEIGHT))

    # Road side lines
    pygame.draw.line(screen, WHITE, (200, 0), (200, HEIGHT), 5)
    pygame.draw.line(screen, WHITE, (800, 0), (800, HEIGHT), 5)

    # Moving road divider lines
    line_y += 10

    if line_y >= 60:
        line_y = 0

    for i in range(0, HEIGHT, 60):

        pygame.draw.rect(
            screen,
            WHITE,
            (490, i + line_y, 20, 40)
        )

    # Player car
    pygame.draw.rect(screen, BLUE, (car_x, car_y, 80, 140))

    # Car windows
    pygame.draw.rect(screen, BLACK, (car_x + 15, car_y + 20, 50, 40))

    # Wheels
    pygame.draw.circle(screen, BLACK, (car_x + 10, car_y + 30), 10)
    pygame.draw.circle(screen, BLACK, (car_x + 70, car_y + 30), 10)
    pygame.draw.circle(screen, BLACK, (car_x + 10, car_y + 110), 10)
    pygame.draw.circle(screen, BLACK, (car_x + 70, car_y + 110), 10)

    # Enemy cars
    for enemy in enemy_cars:

        enemy[1] += enemy[2]

        # Draw enemy car
        pygame.draw.rect(screen, RED, (enemy[0], enemy[1], 80, 140))

        pygame.draw.rect(screen, BLACK,
                         (enemy[0] + 15, enemy[1] + 20, 50, 40))

        # Reset enemy
        if enemy[1] > HEIGHT:

            enemy[1] = random.randint(-400, -100)

            enemy[0] = random.randint(230, 690)

            enemy[2] = random.randint(5, 10)

            score += 1

        # Collision detection
        player_rect = pygame.Rect(car_x, car_y, 80, 140)

        enemy_rect = pygame.Rect(enemy[0], enemy[1], 80, 140)

        if player_rect.colliderect(enemy_rect):

            game_over = font.render("GAME OVER!", True, YELLOW)

            screen.blit(game_over, (390, 250))

            pygame.display.update()

            pygame.time.delay(3000)

            running = False

    # Score text
    score_text = font.render(f"Score: {score}", True, WHITE)

    screen.blit(score_text, (20, 20))

    # Instructions
    instruction = font.render(
        "LEFT and RIGHT Arrow Keys to Move",
        True,
        WHITE
    )

    screen.blit(instruction, (250, 20))

    pygame.display.update()

pygame.quit()