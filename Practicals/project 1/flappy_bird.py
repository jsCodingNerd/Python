import pygame
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (135, 206, 235)
GREEN = (0, 255, 0)

# Clock for controlling the frame rate
clock = pygame.time.Clock()
FPS = 60

# Bird properties
bird_x = 50
bird_y = HEIGHT // 2
bird_width = 30
bird_height = 30
bird_velocity = 0
gravity = 0.5
jump_strength = -10

# Pipe properties
pipe_width = 50
pipe_gap = 150
pipe_velocity = 5
pipes = []
pipe_timer = 0

# Game variables
score = 0
font = pygame.font.Font(None, 36)

# Function to draw the bird
def draw_bird(x, y):
    pygame.draw.ellipse(screen, GREEN, (x, y, bird_width, bird_height))

# Function to draw pipes
def draw_pipes(pipes):
    for pipe_x, pipe_top, pipe_bottom in pipes:
        pygame.draw.rect(screen, BLACK, (pipe_x, 0, pipe_width, pipe_top))
        pygame.draw.rect(screen, BLACK, (pipe_x, pipe_bottom, pipe_width, HEIGHT - pipe_bottom))

# Main game loop
running = True
while running:
    screen.fill(BLUE)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            bird_velocity = jump_strength

    # Bird movement
    bird_velocity += gravity
    bird_y += bird_velocity

    # Pipe generation and movement
    pipe_timer += 1
    if pipe_timer > 90:  # Create a new pipe every 90 frames
        pipe_height = random.randint(100, HEIGHT - pipe_gap - 100)
        pipes.append([WIDTH, pipe_height, pipe_height + pipe_gap])
        pipe_timer = 0

    pipes = [[pipe_x - pipe_velocity, pipe_top, pipe_bottom] for pipe_x, pipe_top, pipe_bottom in pipes if pipe_x > -pipe_width]

    # Collision detection
    for pipe_x, pipe_top, pipe_bottom in pipes:
        if (bird_x + bird_width > pipe_x and bird_x < pipe_x + pipe_width and 
           (bird_y < pipe_top or bird_y + bird_height > pipe_bottom)) or bird_y + bird_height > HEIGHT:
            running = False  # End the game if a collision occurs

    # Scoring
    for pipe_x, pipe_top, pipe_bottom in pipes:
        if bird_x == pipe_x + pipe_width:
            score += 1

    # Draw bird and pipes
    draw_bird(bird_x, bird_y)
    draw_pipes(pipes)

    # Display score
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    # Update the display
    pygame.display.flip()

    # Cap the frame rate
    clock.tick(FPS)

# Quit Pygame
pygame.quit()
