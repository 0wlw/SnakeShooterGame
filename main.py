import pygame
import random
import time

pygame.init()
pygame.font.init()

gameover_font = pygame.font.SysFont('Arial', 30)

screen_width = 600
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))

grid_size = 20
gridx = 0
gridy = 0
score = 0

laser_yellow = (250, 220, 85)

apple_red = (255, 0, 0)
apple_pos = [580, 460]

snake_green = (0, 255, 0)
snake_x = 400
snake_y = 300
snake_dir = "u"
snake_body = [[400, 300], [400 + grid_size, 300], [400 + 2 * grid_size, 300]]
snake_head = [400, 300]
dead = False

squares = []
for x in range(0, screen_width, grid_size):
    for y in range(0, screen_height, grid_size):
        squares.append((x, y))

bullets = []

######

def draw_grid(grid_size):
    for x in range(0, screen_width, grid_size): 
       for y in range(0, screen_height, grid_size): 
            pygame.draw.rect(screen, (56, 128, 38), pygame.Rect(x, y, grid_size - 2, grid_size - 2))

def add_apples(grid_size=grid_size, squares=squares):
    square = random.choice(squares)
    x = square[0]
    y = square[1]
    pygame.draw.rect(screen, apple_red, pygame.Rect(x + 3, y + 3, grid_size - 8, grid_size - 8))
    return x , y

def shoot_gun(dir=snake_dir, x=snake_head[0], y=snake_head[1]):
    bullets.append([dir, x, y])

def track_projectiles(bullets=bullets):
    for bullet in bullets:
        if -grid_size < bullet[1] < screen_width and -grid_size < bullet[2] < screen_height:
            if bullet[0] == 'u':
                bullet[2] -= grid_size
            elif bullet[0] == 'd':
                bullet[2] += grid_size
            elif bullet[0] == 'l':
                bullet[1] -= grid_size
            elif bullet[0] == 'r':
                bullet[1] += grid_size
            
            pygame.draw.rect(screen, laser_yellow, pygame.Rect(bullet[1] + 3, bullet[2] + 3, grid_size - 8, grid_size - 8))

def game_over(score):
    screen.fill((165, 0, 10))
    string = "Game Over Score: " + str(score)
    text_surface = gameover_font.render(string, False, (0, 0, 0))
    screen.blit(text_surface, (150, 150))
    print(score)


######
start_food = True
running = True
growing = False
gameover = False
while True:
    screen.fill((77, 50, 1)) 

    if gameover:
        game_over(score)
    else:
        draw_grid(grid_size=grid_size)
        pygame.draw.rect(screen, apple_red, pygame.Rect(apple_pos[0] + 3, apple_pos[1] + 3, grid_size - 8, grid_size - 8))

    snake_body.insert(0, list(snake_head))

    track_projectiles()
    track_projectiles()
    for bullet in bullets:
        if bullet[1] == apple_pos[0] and bullet[2] == apple_pos[1]:
            score += 1
            apple_pos[0], apple_pos[1] = add_apples()
            start_food = False
            growing = True
        else: 
            growing = False
    growing = False 
    track_projectiles()
    for bullet in bullets:
        if bullet[1] == apple_pos[0] and bullet[2] == apple_pos[1]:
            score += 1
            apple_pos[0], apple_pos[1] = add_apples()
            start_food = False
            growing = True
        else: 
            growing = False
    if snake_head[0] == apple_pos[0] and snake_head[1] == apple_pos[1]:
        gameover = True
    if not growing:
        snake_body.pop()

    for segment in snake_body:
        pygame.draw.rect(screen, snake_green, pygame.Rect(segment[0] + 3, segment[1] + 3, grid_size - 8, grid_size - 8))

    if snake_dir == 'u':
        snake_head[1] -= grid_size
    elif snake_dir == 'd':
        snake_head[1] += grid_size
    elif snake_dir == 'l':
        snake_head[0] -= grid_size
    elif snake_dir == 'r':
        snake_head[0] += grid_size

    if snake_head[0] < 0 or snake_head[0] > screen_width or snake_head[1] < 0 or snake_head[1] > screen_height:
        gameover = True

    for segment in snake_body:
        if segment[0] == snake_head[0] and segment[1] == snake_head[1]:
            gameover = True

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w and not dead and snake_dir != 'd':
                snake_dir = 'u'
            elif event.key == pygame.K_s and not dead and snake_dir != 'u':
                snake_dir = 'd'
            elif event.key == pygame.K_a and not dead and snake_dir != 'r':
                snake_dir = 'l'
            elif event.key == pygame.K_d and not dead and snake_dir != 'l':
                snake_dir = 'r'
            elif event.key == pygame.K_SPACE and not dead:
                shoot_gun(dir=snake_dir, x=snake_head[0], y=snake_head[1])
            elif event.key == pygame.K_p:
                print(apple_pos)

    pygame.display.update()
    time.sleep(0.2)
