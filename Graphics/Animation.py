##
#Animation of car malfunctioning and backing up into john
#
#@author: Mark Lou
#@course: ICS3UC
#@date: 17/4/25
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
ORANGE = (255, 140, 0)

#Loop until the user clicks the close button.
done = False

#Used to manage how fast the screen updates
clock = pygame.time.Clock()

#Car position and settings
car_x = 900
car_y = 60
car_speed = -4

#Explosion stuff
collision = False
explosion = 0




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
    

    #Person (only shows if collision is false so it disappears when it is set to true)
    if not collision:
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







    #Move the car left if there is no collision
    if not collision:
        car_x += car_speed

    #Check if collision with the car and person happened or not (if the car reaches a certain x value on the screen)
    if car_x < 280 and not collision:
        collision = True




    #Car body
    pygame.draw.polygon(screen, GREY, [(car_x, 600 + car_y), (car_x, 675 + car_y), (car_x + 300, 675 + car_y), (car_x + 300, 600 + car_y)])

    #Car top
    pygame.draw.polygon(screen, GREY, [(car_x + 30, 600 + car_y), (car_x + 70, 540 + car_y), (car_x + 200, 540 + car_y), (car_x + 250, 600 + car_y)])

    #Car windows
    pygame.draw.polygon(screen, LIGHTGREY, [(car_x + 70, 545 + car_y), (car_x + 100, 545 + car_y), (car_x + 100, 595 + car_y), (car_x + 45, 595 + car_y)])
    pygame.draw.polygon(screen, LIGHTGREY, [(car_x + 110, 545 + car_y), (car_x + 190, 545 + car_y),(car_x + 235, 595 + car_y), (car_x + 110, 595 + car_y)])
    pygame.draw.polygon(screen, BLACK, [(car_x + 70, 545 + car_y), (car_x + 100, 545 + car_y), (car_x + 100, 595 + car_y), (car_x + 45, 595 + car_y)], 2)
    pygame.draw.polygon(screen, BLACK, [(car_x + 110, 545 + car_y), (car_x + 190, 545 + car_y),(car_x + 235, 595 + car_y), (car_x + 110, 595 + car_y)], 2)

    #Car wheels
    pygame.draw.circle(screen, BLACK, [car_x + 30, 675 + car_y], 25)
    pygame.draw.circle(screen, BLACK, [car_x + 270, 675 + car_y], 25)

    #Car details
    pygame.draw.rect(screen, BLACK, [car_x + 120, 615 + car_y, 20, 5])
    pygame.draw.line(screen, BLACK, (car_x + 105, 540 + car_y), (car_x + 105, 675 + car_y), 2)
    pygame.draw.line(screen, BLACK, (car_x + 30, 600 + car_y), (car_x + 250, 600 + car_y), 2)
    pygame.draw.rect(screen, BLACK, [car_x - 20, 650 + car_y, 25, 10], border_radius=20)





    #Explosion
    if collision:
        explosion += 15
        if explosion < 200:
            pygame.draw.circle(screen, ORANGE, (250, 600), explosion)
            pygame.draw.circle(screen, RED, (250, 600), explosion // 2)
            pygame.draw.circle(screen, YELLOW, (250, 600), explosion // 4)



    #Grass 
    for x in range(0, 1000, 30):
        pygame.draw.polygon(screen, GREEN, [(x, 750),(x + 15, 735),(x + 30, 750),(x + 30, 780),(x, 780)])
    pygame.draw.rect(screen, GREEN, [0, 760, 1000, 40])


    #Sun
    pygame.draw.circle(screen, YELLOW, [750, 100 + car_y], 80)






    #Update Screen
    pygame.display.flip()
    clock.tick(60)

#Close the window and quit
pygame.quit()