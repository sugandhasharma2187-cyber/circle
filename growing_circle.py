import pygame
W = 650
H = 650
screen = pygame.display.set_mode((650,650))
screen.fill("yellow")
blue = (0,0,255)
pygame.display.update()

class Circle:
    def __init__(self,color,pos,radius,width):
        self.color = color
        self.pos = pos
        self.radius = radius
        self.width = width
        self.circle_surface = screen 

    def draw(self):
        self.draw_circle = pygame.draw.circle(self.circle_surface,
                                              self.color,
                                              self.pos,
                                              self.radius,
                                              self.width)
        

    def grow(self,r):
        self.radius = self.radius + r
        self.draw_circle = pygame.draw.circle(self.circle_surface,
                                                      self.color,
                                                      self.pos,
                                                      self.radius,
                                                      self.width)

circle_green = Circle(blue,(325,325),20,0)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            circle_green.draw()
            pygame.display.update()
        elif event.type == pygame.MOUSEBUTTONUP:
            circle_green.grow(20)
            pygame.display.update()



        