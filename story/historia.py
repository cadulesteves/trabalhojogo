
import pygame as game
from pathlib import Path

textDelay = 0.13
transitionDelay = 0.3

dir = Path(__file__).resolve().parent

def createSceneState():

    stateData = {
        'paragraphIndex': 0,
        'textTimer': 0,
        'wordIndex': 0,
        'transitionTimer': 0,
        'transitioning': 'yes',
        'text': '',
        'finish': False
    }

    return stateData


def drawScene(screen, dt, state, scene):
    screen.fill((0, 0, 0))

    if not state['text']:
        with open(dir / f'cena{scene}.txt', 'r', encoding='utf8') as currentScene:
            state['text'] = currentScene.read()

    text = state['text']
    paragraphs = text.strip().split('\n\n')

    if state['paragraphIndex'] >= len(paragraphs):
        state['finish'] = True
        return

    if state['transitioning'] == 'yes':
        state['transitionTimer'] += dt

        if state['transitionTimer'] >= transitionDelay:
            state['transitioning'] = 'no'
            state['transitionTimer'] = 0

        else:
            return

    else:
        paragraph = paragraphs[state['paragraphIndex']]
        words = paragraph.split()

        state['textTimer'] += dt

        if state['textTimer'] >= textDelay:
            if state['wordIndex'] < len(words):
                state['wordIndex'] += 1

            else:
                state['paragraphIndex'] += 1
                state['wordIndex'] = 0

                if state['paragraphIndex'] < len(paragraphs):
                    state['transitioning'] = 'yes'

            state['textTimer'] -= textDelay

        visibleWords = words[:state['wordIndex']]

        x = 40
        y = 20

        maxWidth = 1400
        font = game.font.Font(None, 110)
        line = ''

        for word in visibleWords:
            if font.size(line + word + ' ')[0] <= maxWidth:
                line += word + ' '

            else:
                caption = font.render(line, True, (255, 255, 255))
                screen.blit(caption, (x, y))

                y += 100
                line = word + ' '


        if line:
            caption = font.render(line, True, (255, 255, 255))
            screen.blit(caption, (x, y))