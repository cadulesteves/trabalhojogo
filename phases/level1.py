import pygame as game
from interface import grid
from system.definitions import definition
from interface.towerHud import drawHud, selectTower

def renderPhase1(screen):
    screen.fill((0, 0, 0))
    grid.makeGrid(screen)
    drawHud(screen)