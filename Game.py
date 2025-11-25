
import pygame
#Set the games stuff
squaresizex, squaresizey = 20,20
color = (255,255,255)
framerate = 144
width = 800
height = 800
screen_color = 255,0,0
# Drawing Code

isPressed = False
erasecolor = screen_color
clock = pygame.time.Clock()
running = True
surface = pygame.display.set_mode((width,height)) 
def drawCircle(surface,x,y):
      pygame.draw.rect(surface, color, pygame.Rect(x, y, squaresizex, squaresizey))
while running:
    mouseX, mouseY = pygame.mouse.get_pos()

    clock.tick(framerate)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if pygame.key.get_pressed()[pygame.K_r]:
            surface.fill((0,0,0))
        if pygame.key.get_pressed()[pygame.K_d]:    
            print("Mouse is at the coordinates:", "(",mouseX,",",mouseY,")")
        if pygame.key.get_pressed()[pygame.K_ESCAPE]:
            running = False
        if pygame.key.get_pressed()[pygame.K_PAGEUP]:
                framerate += 1
                print("Changed Framerate to: ",framerate)
        elif pygame.key.get_pressed()[pygame.K_PAGEDOWN]:
                framerate -= 1
                print("Changed Framerate to: ",framerate)
        if event.type == pygame.MOUSEBUTTONDOWN:
           isPressed = True
        elif event.type == pygame.MOUSEBUTTONUP:
            isPressed = False
        if event.type == pygame.MOUSEMOTION and isPressed == True:
             (x,y) = pygame.mouse.get_pos()
             drawCircle(surface,x,y)
        
    pygame.display.flip()
    