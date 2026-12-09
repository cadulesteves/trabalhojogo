import pygame as game
from system.definitions import definition

def makeGrid(screen):

    x = 0
    y = 0

    columns = definition['width'] // definition['cellSide']
    rows = definition['height'] // definition['cellSide']

    for row in range(rows):
        game.draw.line(screen, (255, 255, 255), (0, y), (definition['width'], y))

        y += definition['cellSide']

    for column in range(columns):
        game.draw.line(screen, (255, 255, 255), (x, 0), (x, definition['height']))

        x += definition['cellSide']

    grid = [[0 for column in range(columns)] for row in range(2)]

    return grid