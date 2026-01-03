import pygame
from constants import *
from circleshape import *
#from constants import *


# class  circleShape to provide
# draw and update methods for Player 
# Added here to overcome import problems
#=================================================

#class CircleShape(pygame.sprite.Sprite):
    #def __init__(self, x, y, radius):
        ## we will be using this later
        #if hasattr(self, "containers"):
            #super().__init__(self.containers)
        #else:
            #super().__init__()

        #self.position = pygame.Vector2(x, y)
        #self.velocity = pygame.Vector2(0, 0)
        #self.radius = radius

    #def draw(self, screen):
        ## sub-classes must override
        #points = self.triangle()
        #pygame.draw.polygon(screen, white, points, width=2)
        #pass

    #def update(self, dt):
        ## sub-classes must override
        #pass

#===============================================

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        #self.timer = 0
    
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    
    def draw(self, screen):
        pygame.draw.polygon(screen,"white", self.triangle(), width=2) 
        
        
    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt
        
    
    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_w]:
            self.move(dt)
            
            
            
    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector
    
        
        

#=============================================

