import pygame
pygame.init()
screen = pygame.display.set_mode((800,800))
pygame.display.set_caption("Shapes.")
while True:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()
    screen.fill("White")
    pygame.display.update()        









