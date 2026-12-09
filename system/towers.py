import pygame as game
from system.definitions import definition


def positionTower(event, tower, grid):

    if event.type == game.MOUSEBUTTONDOWN and event.button == 1:
        mouse = event.pos

        finishX = definition['gridX'] + len(grid[0]) * definition['cellSide']
        finishY = definition['gridY'] + len(grid) * definition['cellSide']

        if definition['gridX'] <= mouse[0] < finishX and definition['gridY'] <= mouse[1] < finishY:

            column = (mouse[0] - definition['gridX']) // definition['cellSide']
            row = (mouse[1] - definition['gridY']) // definition['cellSide']

            if grid[row][column] is None:
                grid[row][column] = tower
                return grid
