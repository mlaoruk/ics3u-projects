##
#Picture of guy standing next to his tiny car
#
#@author: Mark Lou
#@course: ICS3UC
#@date: 7/4/25
##

##Pygame setup
import pygame
pygame.init()
size = (1000, 800)
screen = pygame.display.set_mode(size)
pygame.display.set_caption("john and his tiny car")

##MODEL - Data used in system
#Define some colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
SKIN = (255, 219, 172)
DARKBLUE = (66, 93, 140)
GREY = (150, 150, 150)
LIGHTGREY = (200, 200, 200)
LIGHTBLUE = (173, 216, 240)
YELLOW = (255, 204, 51)

#Loop until the user clicks the close button.
done = False

#Used to manage how fast the screen updates
clock = pygame.time.Clock()

##Main Program Loop
while not done:
    ##CONTROL
    #Check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    ##VIEW
    
    # Clear screen
    screen.fill(WHITE)
    
    
    #Background
    for x in range(75): 
        SKY = (150-x*2,206-x*2,235-x*2)
        pygame.draw.rect(screen,SKY,[0,0+10*x,1000,10])
    

    #Person
    pygame.draw.ellipse(screen, SKIN, [240, 520, 20, 40])  #neck
    pygame.draw.rect(screen, SKIN, [200, 565, 20, 85], border_radius=5)  #left arm
    pygame.draw.rect(screen, SKIN, [280, 565, 20, 85], border_radius=5)  #right arm
    pygame.draw.rect(screen, DARKBLUE, [220, 645, 20, 110], border_radius=20)  #left leg
    pygame.draw.rect(screen, DARKBLUE, [260, 645, 20, 110], border_radius=20)  #right leg
    pygame.draw.rect(screen, BLUE, [220, 540, 60, 120], border_radius=30)  #body
    pygame.draw.circle(screen, SKIN, [210, 657], 15)  #left hand
    pygame.draw.circle(screen, SKIN, [290, 657], 15)  #right hand
    pygame.draw.circle(screen, SKIN, [250, 485], 40)  #head

    #Face
    pygame.draw.circle(screen, BLACK, [235, 475], 5)  #Left eye
    pygame.draw.circle(screen, BLACK, [265, 475], 5)  #Right eye
    pygame.draw.polygon(screen, BLACK, [(250, 482), (245, 497), (255, 497)])  #Nose
    pygame.draw.arc(screen, BLACK, [230, 495, 40, 20], 3.1415926535, 0, 2)  #Smile






    #Car y-offset to make it easier to adjust the car up and down
    car_y_offset = 60

    #Car body
    pygame.draw.polygon(screen, GREY, [(600, 600 + car_y_offset), (600, 675 + car_y_offset), (900, 675 + car_y_offset), (900, 600 + car_y_offset)])
    

    #Car top
    pygame.draw.polygon(screen, GREY, [(630, 600 + car_y_offset), (670, 540 + car_y_offset), (800, 540 + car_y_offset), (850, 600 + car_y_offset)])

    #Car windows
    pygame.draw.polygon(screen, LIGHTGREY, [(670, 545 + car_y_offset), (700, 545 + car_y_offset), (700, 595 + car_y_offset), (645, 595 + car_y_offset)])
    pygame.draw.polygon(screen, LIGHTGREY, [(710, 545 + car_y_offset), (790, 545 + car_y_offset), (835, 595 + car_y_offset), (710, 595 + car_y_offset)])
    pygame.draw.polygon(screen, BLACK, [(670, 545 + car_y_offset), (700, 545 + car_y_offset), (700, 595 + car_y_offset), (645, 595 + car_y_offset)], 2)
    pygame.draw.polygon(screen, BLACK, [(710, 545 + car_y_offset), (790, 545 + car_y_offset), (835, 595 + car_y_offset), (710, 595 + car_y_offset)], 2)

    #Car wheels
    pygame.draw.circle(screen, BLACK, [630, 675 + car_y_offset], 25)
    pygame.draw.circle(screen, BLACK, [870, 675 + car_y_offset], 25)

    #Car door handle
    pygame.draw.rect(screen, BLACK, [720, 615 + car_y_offset, 20, 5])

    #Car lines
    pygame.draw.line(screen, BLACK, (705, 540 + car_y_offset), (705, 675 + car_y_offset), 2)
    pygame.draw.line(screen, BLACK, (630, 600 + car_y_offset), (850, 600 + car_y_offset), 2)

    #Exhaust pipe
    pygame.draw.rect(screen, BLACK, [580, 650 + car_y_offset, 25, 10], border_radius=20)




    #Grass 
    for x in range(0, 1000, 30):
        pygame.draw.polygon(screen, GREEN, [(x, 750),(x + 15, 735),(x + 30, 750),(x + 30, 780),(x, 780)])
    pygame.draw.rect(screen, GREEN, [0, 760, 1000, 40])


    #Sun
    pygame.draw.circle(screen, YELLOW, [750, 100 + car_y_offset], 80)






    #Update Screen
    pygame.display.flip()
    clock.tick(60)

#Close the window and quit
pygame.quit()