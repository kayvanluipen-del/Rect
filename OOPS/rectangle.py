import pygame
pygame.init()

screen=pygame.display.set_mode((600,600))

white = (255,255,255)
black = (0,0,0)
red = (255,0,0)
green = (0,255,0)
blue = (0,0,255)

screen.fill(white)

pygame.display.update()

class Rect():
    def __init__(self,color,dimensions):
        self.rect_surf=screen
        self.rect_color=color
        self.rect_dimensions=dimensions


    def draw(self):
        self.Draw_rect=pygame.draw.rect( self.rect_surf,self.rect_color,self.rect_dimensions)

greenRect = Rect(green,(50,20,100,200))
redRect = Rect(red,(150,200,150,150))
blueRect = Rect(blue,(300,400,200,200))

greenRect.draw()
redRect.draw()
blueRect.draw()

pygame.display.update()

rwåunning = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()



























