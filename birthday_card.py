import pygame
pygame.init()

WIDTH = 600
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH,HEIGHT))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

            image = pygame.image.load("balloon.jpg")
            image = pygame.transform.scale(image,(WIDTH,HEIGHT))
            screen.blit(image,(0,0))
            pygame.display.update()












                            #IT IS MY MUM BIRTHDAY TODAY