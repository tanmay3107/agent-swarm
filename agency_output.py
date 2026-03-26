# snake.py
import pygame
from random import randint
import math

pygame.init()

# screen settings
WIDTH = 800
HEIGHT = 600
FPS = 60

# colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# game settings
SNAKE_SIZE = 10
FOOD_SIZE = SNAKE_SIZE * 2
SPEED = 4

# init screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()

# snake variables
snake_head_x = WIDTH // 2
snake_head_y = HEIGHT // 2
snake_direction = "right"
snake_body = []

# food variables
food_x = randint(0, WIDTH - FOOD_SIZE)
food_y = randint(0, HEIGHT - FOOD_SIZE)

def draw_snake():
    global snake_body
    for x, y in snake_body:
        pygame.draw.rect(screen, BLACK, (x, y, SNAKE_SIZE, SNAKE_SIZE))

def draw_food():
    pygame.draw.rect(screen, WHITE, (food_x, food_y, FOOD_SIZE, FOOD_SIZE))

def check_collision():
    global snake_head_x, snake_head_y
    if snake_head_x < 0 or snake_head_x >= WIDTH:
        return True
    elif snake_head_y < 0 or snake_head_y >= HEIGHT:
        return True

    for x, y in snake_body:
        if (x == snake_head_x and y == snake_head_y):
            return True

def move_snake():
    global snake_direction, snake_head_x, snake_head_y
    if snake_direction == "up":
        snake_head_y -= SPEED
    elif snake_direction == "down":
        snake_head_y += SPEED
    elif snake_direction == "left":
        snake_head_x -= SPEED
    else:
        snake_head_x += SPEED

def check_eat():
    global food_x, food_y, snake_body, snake_head_x, snake_head_y
    if (snake_head_x >= food_x and snake_head_x <= food_x + FOOD_SIZE) and \
       (snake_head_y >= food_y and snake_head_y <= food_y + FOOD_SIZE):
        pygame.event.post(pygame.event.Event(pygame.USEREVENT))

def add_snake():
    global snake_body, snake_direction
    if snake_direction == "up":
        snake_body.insert(0, (snake_head_x, snake_head_y - SNAKE_SIZE))
    elif snake_direction == "down":
        snake_body.insert(0, (snake_head_x, snake_head_y + SNAKE_SIZE))
    elif snake_direction == "left":
        snake_body.insert(0, (snake_head_x - SNAKE_SIZE, snake_head_y))
    else:
        snake_body.insert(0, (snake_head_x + SNAKE_SIZE, snake_head_y))

def remove_snake():
    global snake_body
    if len(snake_body) > 1:
        del snake_body[-1]

# main game loop
running = True
while running:

    # handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and snake_direction != "down":
                snake_direction = "up"
            elif event.key == pygame.K_DOWN and snake_direction != "up":
                snake_direction = "down"
            elif event.key == pygame.K_LEFT and snake_direction != "right":
                snake_direction = "left"
            else:
                snake_direction = "right"

        # food eaten
        elif event.type == pygame.USEREVENT:
            food_x = randint(0, WIDTH - FOOD_SIZE)
            food_y = randint(0, HEIGHT - FOOD_SIZE)

    # game logic
    move_snake()
    check_collision()

    if not check_collision():
        add_snake()
        remove_snake()

    check_eat()

    # update screen
    screen.fill(WHITE)
    draw_food()
    draw_snake()
    pygame.display.flip()

    clock.tick(FPS)

pygame.quit()