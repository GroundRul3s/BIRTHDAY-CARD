import pygame
import time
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

        font = pygame.font.SysFont("Times New Roman",73)
        text = font.render("Happy",True,(0,0,0))
        text2 = font.render("Birthday",True,(0,0,0))

        screen.blit(text,(150,200))
        screen.blit(text2,(200,273))
        
        pygame.display.update()

        time.sleep(3)

        image2 = pygame.image.load("gift.jpg")
        screen.blit(image2,(0,0))

        font = pygame.font.SysFont("Arial",56)
        text3 = font.render("Have a bright",True,(0,0,0)) 
        text4 = font.render(" future ahead",True,(0,0,0))
        screen.blit(text3,(130,200))
        screen.blit(text4,(170,256))


        pygame.display.update()

        time.sleep(3)
        
        image3 = pygame.image.load("cake.jpg")
        image3 = pygame.transform.scale(image3,(WIDTH,HEIGHT))
        screen.blit(image3,(0,0))

        pygame.display.update()

        time.sleep(3)




                            #IT IS MY MUM BIRTHDAY TODAY
