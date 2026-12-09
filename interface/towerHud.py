
import pygame as game
from data.towersData import dataTowers
from system.definitions import definition
from system import towers
from interface import grid

def drawHud(screen):
    towers = dataTowers()
    x = 0
    hud = []

    font = game.font.Font(None, 30)

    for tower in towers:
        towerRect = game.Rect(x, 0, 150, 80)

        game.draw.rect(screen, (255, 255, 255), towerRect)

        caption = font.render(tower.name, True, (0, 0, 0))
        nameRect = caption.get_rect(center=towerRect.center)

        screen.blit(caption, nameRect)

        hud.append((tower, towerRect))

        x += 150

    return hud

def selectTower(event, hud):

    if event.type == game.MOUSEBUTTONDOWN and event.button == 1:

        mouse = event.pos

        for tower, towerRect in hud:

            if towerRect.collidepoint(mouse):
                return tower