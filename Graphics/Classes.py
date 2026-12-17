##
#Crazy shapes
#
#@author: Mark Lou
#@course: ICS3UC
#@date: 5/13/25
##

##Classes
#Class to define shapes


#Rectangle class
class Rectangle:
    def __init__(self):
        self.pos = [random.randint(0, 950), random.randint(0, 750)]
        self.size = [random.randint(20, 70), random.randint(20, 70)]
        self.colour = [random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)]
        self.speed = [random.randint(-3, 3), random.randint(-3, 3)]

    def draw(self, screen):
        x = self.pos[0]
        y = self.pos[1]
        w = self.size[0]
        h = self.size[1]
        pygame.draw.rect(screen, self.colour, [x, y, w, h])

    def move(self, screen):
        self.pos[0] += self.speed[0]
        self.pos[1] += self.speed[1]

        #Bounce off left and right walls
        if self.pos[0] + self.size[0] > screen.get_width():
            self.speed[0] *= -1
            self.pos[0] = screen.get_width() - self.size[0]
        elif self.pos[0] < 0:
            self.speed[0] *= -1
            self.pos[0] = 0

        #Bounce off top and bottom walls
        if self.pos[1] + self.size[1] > screen.get_height():
            self.speed[1] *= -1
            self.pos[1] = screen.get_height() - self.size[1]
        elif self.pos[1] < 0:
            self.speed[1] *= -1
            self.pos[1] = 0

#Ellipse class
class Ellipse:
    def __init__(self):
        self.pos = [random.randint(0, 950), random.randint(0, 750)]
        self.size = [random.randint(20, 70), random.randint(20, 70)]
        self.colour = [random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)]
        self.speed = [random.randint(-3, 3), random.randint(-3, 3)]

    def draw(self, screen):
        x = self.pos[0]
        y = self.pos[1]
        w = self.size[0]
        h = self.size[1]
        pygame.draw.ellipse(screen, self.colour, [x, y, w, h])

    def move(self, screen):
        self.pos[0] += self.speed[0]
        self.pos[1] += self.speed[1]

        if self.pos[0] + self.size[0] > screen.get_width():
            self.speed[0] *= -1
            self.pos[0] = screen.get_width() - self.size[0]
        elif self.pos[0] < 0:
            self.speed[0] *= -1
            self.pos[0] = 0

        if self.pos[1] + self.size[1] > screen.get_height():
            self.speed[1] *= -1
            self.pos[1] = screen.get_height() - self.size[1]
        elif self.pos[1] < 0:
            self.speed[1] *= -1
            self.pos[1] = 0


##Main

##Pygame setup
import pygame
import random
pygame.init()
size = (1000, 800)
screen = pygame.display.set_mode(size)
pygame.display.set_caption("Crazy Shapes")

##MODEL - Data used in the system
#Define some colors 
BLACK    = (   0,   0,   0)
WHITE    = ( 255, 255, 255)
BLUE     = (   0,   0, 255)
GREEN    = (   0, 255,   0)
RED      = ( 255,   0,   0) 

#Loop until the user clicks the close button.
done = False
clock = pygame.time.Clock()
 
#Define shapes
shapeList = []

#Add rectangles to list
for i in range(1000):
    shapeList.append(Rectangle())

#Add ellipses to list
for i in range(1000):
    shapeList.append(Ellipse())


##Main Program Loop
while not done:
    ##CONTROL
    #Check for events
    for event in pygame.event.get():
        #User key commands
        if event.type == pygame.QUIT: 
            done = True

    #Movements
    for shape in shapeList:
        shape.move(screen)

    ##VIEW
    #Clear the screen
    screen.fill(BLACK)

    #Draw all the shapes in the list
    for shape in shapeList:
        shape.draw(screen)


    #Update the screen
    pygame.display.flip()
    clock.tick(60)
 
#Close the window and quit
pygame.quit()