
import pygame
import random

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 500
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python Car Racing Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 150, 0)
RED = (255, 0, 0)
GRAY = (100, 100, 100)

clock = pygame.time.Clock()

# Player car
car_width = 50
car_height = 80
car_x = 225
car_y = 480
car_speed = 7

# Enemy car
enemy_width = 50
enemy_height = 80
enemy_x = random.randint(100, 350)
enemy_y = -100
enemy_speed = 6

score = 0
font = pygame.font.SysFont(None, 35)

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Keyboard controls
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and car_x > 100:
        car_x -= car_speed

    if keys[pygame.K_RIGHT] and car_x < 350:
        car_x += car_speed

    # Background
    screen.fill(GREEN)

    # Road
    pygame.draw.rect(screen, GRAY, (75, 0, 350, HEIGHT))

    # Road lines
    for y in range(0, HEIGHT, 100):
        pygame.draw.rect(screen, WHITE, (245, y, 10, 50))

    # Player car
    pygame.draw.rect(screen, RED,
                     (car_x, car_y, car_width, car_height))

    # Enemy car
    pygame.draw.rect(screen, BLACK,
                     (enemy_x, enemy_y, enemy_width, enemy_height))

    # Enemy movement
    enemy_y += enemy_speed

    if enemy_y > HEIGHT:
        enemy_y = -100
        enemy_x = random.randint(100, 350)
        score += 1

    # Collision detection
    player_rect = pygame.Rect(car_x, car_y,
                              car_width, car_height)

    enemy_rect = pygame.Rect(enemy_x, enemy_y,
                             enemy_width, enemy_height)

    if player_rect.colliderect(enemy_rect):
        print("GAME OVER!")
        print("Your Score:", score)
        running = False

    # Score
    score_text = font.render(
        "Score: " + str(score), True, WHITE
    )
    screen.blit(score_text, (10, 10))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
