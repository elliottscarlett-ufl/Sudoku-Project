import pygame


# colors used on every screen, change as needed
BACKGROUND_COLOR = (245, 245, 245)
TEXT_COLOR = (0, 0, 0)
BUTTON_COLOR = (250, 100, 50)
BUTTON_BORDER_COLOR = (150, 50, 50)
BUTTON_TEXT_COLOR = (255, 255, 255)



# draws a line of text at an xy point (centered at the coordinates)
def draw_text(screen, text, size, color, x, y):
    font = pygame.font.SysFont("arial", size, bold=True)
    surface = font.render(text, True, color)
    screen.blit(surface, surface.get_rect(center=(x, y)))


# draws the row of buttons
# returns a dictionary of {button name: button rectangle}
# draws the row of buttons
# returns a dictionary of {button name: button rectangle}
def draw_button_row(screen, names, center_y):
    screen_width = screen.get_width()
    buttons = {}

    for i, name in enumerate(names):
        rect = pygame.Rect(0, 0, screen_width // 5, screen_width // 12)
        rect.center = (screen_width * (i + 1) // (len(names) + 1), center_y)

        pygame.draw.rect(screen, BUTTON_COLOR, rect)
        pygame.draw.rect(screen, BUTTON_BORDER_COLOR, rect, 4)
        draw_text(screen, name.upper(), screen_width // 28,
                  BUTTON_TEXT_COLOR, rect.center[0], rect.center[1])

        buttons[name] = rect

    return buttons


# returns the name of the button at the clicked position, or None if theres not a button there
def get_clicked_button(buttons, position):
    for name, rect in buttons.items():
        if rect.collidepoint(position):
            return name
    return None


# game start screen with the three difficulty buttons
def draw_start_screen(screen):
    width = screen.get_width()
    height = screen.get_height()
    screen.fill(BACKGROUND_COLOR)

    draw_text(screen, "Welcome to Sudoku", width // 11,
              TEXT_COLOR, width // 2, height // 4)
    draw_text(screen, "Select Game Mode:", width // 15,
              TEXT_COLOR, width // 2, height // 2)

    return draw_button_row(screen, ["easy", "medium", "hard"],
                           height * 2 // 3)


# screen shown when the board is solved correctly
def draw_game_won_screen(screen):
    width = screen.get_width()
    height = screen.get_height()
    screen.fill(BACKGROUND_COLOR)

    draw_text(screen, "Game Won!", width // 8,
              TEXT_COLOR, width // 2, height // 3)

    return draw_button_row(screen, ["exit"], height * 3 // 5)


# screen shown when the board is full but solved incorrectly
def draw_game_over_screen(screen):
    width = screen.get_width()
    height = screen.get_height()
    screen.fill(BACKGROUND_COLOR)

    draw_text(screen, "Game Over :(", width // 8,
              TEXT_COLOR, width // 2, height // 3)

    return draw_button_row(screen, ["restart"], height * 3 // 5)


# buttons shown below the board while the game is in progress
# the window needs to be a bit tall so theres room under the board for the buttons
def draw_game_buttons(screen):
    center_y = (screen.get_width() + screen.get_height()) // 2
    return draw_button_row(screen, ["reset", "restart", "exit"], center_y)
