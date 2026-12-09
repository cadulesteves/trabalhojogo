import pygame as game

def drawMenu(screen):
    width, height = screen.get_size()

    screen.fill((25, 25, 25))

    logoWidth = 600
    logoHeight, logoX, logoY = 300, (width - logoWidth) // 2, 120

    logo = game.Rect(
        logoX, 
        logoY,
        logoWidth, 
        logoHeight
        ) 

    game.draw.rect(
        screen, 
        (255, 255, 255),
        (logo)
        )

    font = game.font.Font(None, 55)

    buttonWidth = 250
    buttonHeight, buttonX, buttonY  = 80, (width - buttonWidth) // 2, 600

    button = game.Rect(
        buttonX,
        buttonY,
        buttonWidth,
        buttonHeight
    )

    game.draw.rect(
        screen,
        (255, 255, 255),
        (button)
    )

    text = 'Iniciar'
    caption = font.render(text, True, (0, 0, 0))
    textRect = caption.get_rect(center=button.center)
    screen.blit(caption, textRect)

    return button