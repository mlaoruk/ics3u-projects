##
#Interactive car and sun (left and right keys for car) with john
#Kill john or kill car... or kill both? the choice is yours!
#
#@author: Mark Lou
#@course: ICS3UC
#@date: 2025/5/2
##

##Pygame setup
import pygame
import os
from pygame import mixer
pygame.init()
size = (1000, 800)
screen = pygame.display.set_mode(size)
pygame.display.set_caption("john and his tiny car")
mixer.init()

os.chdir(os.path.dirname(os.path.abspath(__file__)))

#Colors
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

#Images and Sounds
background = pygame.image.load('Images/background.jpg') #Background
birds = pygame.image.load('Images/birds.gif') #Birds

mixer.music.load("Sounds/music.mp3") #Background music
mixer.music.set_volume(2)
mixer.music.play()

explosionSound = pygame.mixer.Sound("Sounds/explosion.mp3") #Explosion


#Game variables
done = False
clock = pygame.time.Clock()
carX = 900
carY = 60
carVelocity = 5
collisionPerson = False
collisionCar = False
collisionBirds = False
explosion = 0
explosion2 = 0
birdsX = 0 #Birds x value placeholder
sunX, sunY = 750, 160 #Sun start position


#Functions
def drawPerson(): #Person drawing
    pygame.draw.ellipse(screen, SKIN, [240, 520, 20, 40])  #neck
    pygame.draw.rect(screen, SKIN, [200, 565, 20, 85], border_radius=5)  #left arm
    pygame.draw.rect(screen, SKIN, [280, 565, 20, 85], border_radius=5)  #right arm
    pygame.draw.rect(screen, DARKBLUE, [220, 645, 20, 110], border_radius=20)  #left leg
    pygame.draw.rect(screen, DARKBLUE, [260, 645, 20, 110], border_radius=20)  #right leg
    pygame.draw.rect(screen, BLUE, [220, 540, 60, 120], border_radius=30)  #body
    pygame.draw.circle(screen, SKIN, [210, 657], 15)  #left hand
    pygame.draw.circle(screen, SKIN, [290, 657], 15)  #right hand
    pygame.draw.circle(screen, SKIN, [250, 485], 40)  #head
    pygame.draw.circle(screen, BLACK, [235, 475], 5)  #left eye
    pygame.draw.circle(screen, BLACK, [265, 475], 5)  #right eye
    pygame.draw.polygon(screen, BLACK, [(250, 482), (245, 497), (255, 497)])  #nose
    pygame.draw.arc(screen, BLACK, [230, 495, 40, 20], 3.14159, 0, 2)  #smile

def drawCar(x, y): #Car drawing
    pygame.draw.polygon(screen, GREY, [(x, 600 + y), (x, 675 + y), (x + 300, 675 + y), (x + 300, 600 + y)])
    pygame.draw.polygon(screen, GREY, [(x + 30, 600 + y), (x + 70, 540 + y), (x + 200, 540 + y), (x + 250, 600 + y)])
    pygame.draw.polygon(screen, LIGHTGREY, [(x + 70, 545 + y), (x + 100, 545 + y), (x + 100, 595 + y), (x + 45, 595 + y)])
    pygame.draw.polygon(screen, LIGHTGREY, [(x + 110, 545 + y), (x + 190, 545 + y),(x + 235, 595 + y), (x + 110, 595 + y)])
    pygame.draw.polygon(screen, BLACK, [(x + 70, 545 + y), (x + 100, 545 + y), (x + 100, 595 + y), (x + 45, 595 + y)], 2)
    pygame.draw.polygon(screen, BLACK, [(x + 110, 545 + y), (x + 190, 545 + y),(x + 235, 595 + y), (x + 110, 595 + y)], 2)
    pygame.draw.circle(screen, BLACK, [x + 30, 675 + y], 25)
    pygame.draw.circle(screen, BLACK, [x + 270, 675 + y], 25)
    pygame.draw.rect(screen, BLACK, [x + 120, 615 + y, 20, 5])
    pygame.draw.line(screen, BLACK, (x + 105, 540 + y), (x + 105, 675 + y), 2)
    pygame.draw.line(screen, BLACK, (x + 30, 600 + y), (x + 250, 600 + y), 2)
    pygame.draw.rect(screen, BLACK, [x - 20, 650 + y, 25, 10], border_radius=20)








#Main game loop
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    #Background
    screen.fill(WHITE)
    screen.blit(background, (0, 0))

    #Sun
    pygame.draw.circle(screen, YELLOW, [int(sunX), int(sunY)], 80) #Drawing
    mouseX, mouseY = pygame.mouse.get_pos() #Getting x and y coordinates of mouse
    sunX += (mouseX - sunX) * 0.01 #Modifying the x value of sun in order to move towards the mouse
    sunY += (mouseY - sunY) * 0.01 #Modifying the y value of sun in order to move towards the mouse

    
    
    


    #Collision rectangles for car and sun
    carBorder = pygame.Rect(carX, 540 + carY, 300, 135)  #approximate size of car
    sunBorder = pygame.Rect(sunX - 80, sunY - 80, 160, 160)  #sun is a circle with radius 80

    #Collision between sun and car
    if sunBorder.colliderect(carBorder) and not collisionCar:
        collisionCar = True
        explosionSound.play()
    
    if not collisionCar:
        drawCar(carX, carY)
    
        #Controls
        keys = pygame.key.get_pressed() #If keys are pressed
        if keys[pygame.K_LEFT]: #Move car left
            carSpeed = -carVelocity
        elif keys[pygame.K_RIGHT]: #Move car right
            carSpeed = carVelocity
        else:
            carSpeed = 0 #If nothing pressed then dont move car

        carX += carSpeed
        carX = max(0, min(carX, size[0] - 300))  #Stop the car from getting out of bounds

    if collisionCar: #Explosion graphics (circles that pop)
        explosion2 += 15
        if explosion2 < 200:
            pygame.draw.circle(screen, ORANGE, (carX + 145, carY + 600), explosion2)
            pygame.draw.circle(screen, RED, (carX + 145, carY + 600), explosion2 // 2)
            pygame.draw.circle(screen, YELLOW, (carX + 145, carY + 600), explosion2 // 4)








    #Drawing
    if not collisionPerson:
        drawPerson()

    #Collision detection between car and person
    if carX < 280 and not collisionPerson:
        collisionPerson = True
        explosionSound.play()


    #Explosion for car and person
    if collisionPerson: #Explosion graphics (circles that pop)
        explosion += 15
        if explosion < 200:
            pygame.draw.circle(screen, ORANGE, (250, 600), explosion)
            pygame.draw.circle(screen, RED, (250, 600), explosion // 2)
            pygame.draw.circle(screen, YELLOW, (250, 600), explosion // 4)




    #Birds
    if not collisionBirds: #Only draws the birds if no collision
        rect = birds.get_rect() 
        rect.center = birdsX, 150
        screen.blit(birds, rect)
        birdsX += 2
    
    birdsBorder = pygame.Rect(birdsX, 150, 100, 70)  #approximate size of birds
    
    #Collision between sun and birds
    if sunBorder.colliderect(birdsBorder) and not collisionBirds:
        collisionBirds = True
        explosionSound.play()
    
    #Explosion for sun and birds
    if collisionBirds: #Explosion graphics (circles that pop)
        explosion += 15
        if explosion < 200:
            pygame.draw.circle(screen, ORANGE, (birdsX, 150), explosion)
            pygame.draw.circle(screen, RED, (birdsX, 150), explosion // 2)
            pygame.draw.circle(screen, YELLOW, (birdsX, 150), explosion // 4)








    #Grass
    for x in range(0, 1000, 30):
        pygame.draw.polygon(screen, GREEN, [(x, 750), (x + 15, 735), (x + 30, 750), (x + 30, 780), (x, 780)])
    pygame.draw.rect(screen, GREEN, [0, 760, 1000, 40])
    



    pygame.display.flip()
    clock.tick(60)

pygame.quit()