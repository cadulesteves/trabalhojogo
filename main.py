import pygame as game
from interface import menu
from story import historia
from phases import level1
from system.definitions import definition
from interface import towerHud

game.init()
screenMode = 'menu'
width = definition['width']
height = definition['height']
clock = game.time.Clock()
run = True
sceneState = historia.createSceneState()

window = game.display.set_mode((width, height))

while run:

    clock.tick(60)
    dt = clock.tick(60) / 1000

    for event in game.event.get():
        if event.type == game.QUIT:
            run = False

        if screenMode == 'menu' and event.type == game.MOUSEBUTTONDOWN:
            if event.button == 1 and button.collidepoint(event.pos):
                screenMode = 'scene1'

    if screenMode == 'menu':
        button = menu.drawMenu(window)

    elif screenMode == 'scene1':
        historia.drawScene(window, dt, sceneState, 1)

        if sceneState['finish']:
            grid = level1.renderPhase1(window)

    game.display.flip()

game.quit()