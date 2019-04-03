from funcLib import *
from pygameFuncLib import *

import pygame
from pygame.locals import *

from math import pi

#Write cool grappling hook game

pygame.init()
setIcon("image.jpg")
display = (800,600)
pygame.display.set_caption("Grappling Hook Game (In Progress)")
window = pygame.display.set_mode(display)

view = [0,0]

##K_something = False

B_1 = False
B_2 = False
B_3 = False
B_4 = False
B_5 = False

white = (255,255,255)
black = (  0,  0,  0)

##hookImg = pygame.image.load("hook.jpg")

class hook:
    lastX = 0
    lastY = 0 
    lastXV = 0
    lastYV = 0
    def __init__(self,x,y,xV = 0,yV = 0,heldBy = False,locked = False):
        self.x = x
        self.y = y
        self.xV = xV
        self.yV = yV
        self.heldBy = heldBy
    def draw(self,Surface,color,radius = 10,width = 0):
        pygame.draw.circle(Surface,color,(int(self.x),int(self.y)),radius,width)
##        global hookImg
##        window.blit(hookImg,(self.x,self.y))
    def resetV(self,x = True,y = True):
        if x:
            self.xV = 0
        if y:
            self.yV = 0
    def changeV(self,x = None,y = None):
        if x == None:
            x = self.xV
        if y == None:
            y = self.yV
        self.xV = x
        self.yV = y
    def alterV(self,x = 0,y = 0):
        self.xV += x
        self.yV += y
    def changePos(self,x = False,y = False):
        if x == False:
            x = self.x
        if y == False:
            y = self.y
        self.x = x
        self.y = y
    def alterPos(self,x = 0,y = 0):
        self.x += x
        self.y += y
    def doMove(self):
        self.lastX = self.x
        self.lastY = self.y
        self.lastXV = self.xV
        self.lastYV = self.xV
        self.x += self.xV
        self.y += self.yV
    def lock(self):
        self.locked = True
        self.x = 0
        self.y = 0
        self.xV = 0
        self.yV = 0

hooks = []

hooks.append(hook(display[0]/2,display[1],1,-10))


class block:
    def __init__(self,x1,y1,x2,y2):
        if x1 == x2 or y1 == y2:
            return False
        self.coor1 = [int(x1),int(y1)]
        self.coor2 = [int(x2),int(y2)]
        self.center = [None]*2
        self.center[0] = (x1+x2)/2
        self.center[1] = (y1+y2)/2
    def draw(self,Surface,color):
        pygame.draw.rect(Surface,color,[self.coor1[0],self.coor1[1],self.coor2[0],self.coor2[1]])
    def getCollision(self,x,y,xV,yV):
        reverseX = False
        reverseY = False
        outline = (
            (
                ((self.coor1[0],self.coor1[1]),(self.coor2[0],self.coor1[1])),
                ((self.coor2[0],self.coor1[1]),(self.coor2[0],self.coor2[1])),
                ((self.coor2[0],self.coor2[1]),(self.coor1[0],self.coor2[1])),
                ((self.coor1[0],self.coor2[1]),(self.coor1[0],self.coor1[1]))
                )
            )
        #If not none
        if not lineIntersection(((x,y),(x+xV,y+yV)),outline[1]) == None or not lineIntersection(((x,y),(x+xV,y+yV)),outline[3]) == None:
            reverseX = True
        if not lineIntersection(((x,y),(x+xV,y+yV)),outline[0]) == None or not lineIntersection(((x,y),(x+xV,y+yV)),outline[2]) == None:
            reverseY = True
        return (reverseX,reverseY)
            

blocks = []

blocks.append(block(0,display[1]*.9,display[0],display[1]))

B_1 = False
B_3 = False

mouseLoc = [0,0]
mouseRel = [0,0]


while pygame.display.get_init():
    window.fill(white)
    blocks[0].draw(window,black)
    hooks[0].draw(window,black)
    
    pygame.display.flip()
    pygame.time.wait(10)

    i = mouseLoc
    mouseLoc = pygame.mouse.get_pos()
    mouseRel[0] = mouseLoc[0] - i[0]
    mouseRel[1] = mouseLoc[1] - i[1]
    
    if B_1:
        hooks[0].changePos(mouseLoc[0],mouseLoc[1])
        hooks[0].changeV(mouseRel[0],mouseRel[1])
    else:
        hooks[0].doMove()
        hooks[0].alterV(0,.1)

    collision = blocks[0].getCollision(hooks[0].x,hooks[0].y,hooks[0].xV,hooks[0].yV)
    print(collision)
##    if collision:
##        print("Collision")
    
    if pygame.display.get_active():
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
##            if event.type == pygame.KEYDOWN:
##                if event.key == K_SPACE:
##                    fullscreen = not fullscreen
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    B_1 = True
##                if event.button == 2:
##                    B_2 = True
                if event.button == 3:
                    B_3 = True
##                if event.button == 4:
##                    B_4 = True
##                if event.button == 5:
##                    B_4 = True
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    B_1 = False
##                if event.button == 2:
##                    B_2 = False
                if event.button == 3:
                    B_3 = False
##                if event.button == 4:
##                    B_4 = False
##                if event.button == 5:
##                    B_4 = False
##if pygame.display.get_init():
##    pygame.quit()
