import pygame

pygame.init()

screen_width = 800
screen_height = 600

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Fitness Advice App")

player = pygame.Rect(50,50,50, 50)

run = True
while run == True:
    screen.fill((0,0,0))

    pygame.draw.rect(screen, (255,0,0), player)

    key = pygame.key.get_pressed()
    if key[pygame.K_RIGHT]:
        player.x += 5
    if key[pygame.K_LEFT]:
        player.x -= 5
    if key[pygame.K_UP]:
        player.y -= 5
    if key[pygame.K_DOWN]:
        player.y += 5

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    pygame.display.update()

    print("Try again !")

circle = pygame.draw.circle(screen, (0,255,0), (400,300), 50)


pygame.quit()
