import pygame
import sys
from board import Board
from screens import (
    draw_start_screen,
    draw_game_won_screen,
    draw_game_over_screen,
    draw_game_buttons,
    get_clicked_button
)

pygame.init()

WIDTH = 540
HEIGHT = 630
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sudoku")

def main():
    state = "start"
    board = None
    difficulty = "easy"

    while True:
        SCREEN.fill((245, 245, 245))

        if state == "start":
            buttons = draw_start_screen(SCREEN)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    clicked = get_clicked_button(buttons, event.pos)
                    if clicked in ["easy", "medium", "hard"]:
                        difficulty = clicked
                        board = Board(WIDTH, WIDTH, SCREEN, difficulty)
                        state = "game"

        elif state == "game":
            board.draw()
            game_buttons = draw_game_buttons(SCREEN)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    clicked_btn = get_clicked_button(game_buttons, event.pos)
                    if clicked_btn == "reset":
                        board.reset_to_original()
                    elif clicked_btn == "restart":
                        state = "start"
                    elif clicked_btn == "exit":
                        pygame.quit()
                        sys.exit()
                    else:
                        click_pos = board.click(event.pos[0], event.pos[1])
                        if click_pos:
                            board.select(click_pos[0], click_pos[1])

                if event.type == pygame.KEYDOWN:
                    if board.selected:
                        if event.key in [pygame.K_1, pygame.K_KP1]:
                            board.sketch(1)
                        elif event.key in [pygame.K_2, pygame.K_KP2]:
                            board.sketch(2)
                        elif event.key in [pygame.K_3, pygame.K_KP3]:
                            board.sketch(3)
                        elif event.key in [pygame.K_4, pygame.K_KP4]:
                            board.sketch(4)
                        elif event.key in [pygame.K_5, pygame.K_KP5]:
                            board.sketch(5)
                        elif event.key in [pygame.K_6, pygame.K_KP6]:
                            board.sketch(6)
                        elif event.key in [pygame.K_7, pygame.K_KP7]:
                            board.sketch(7)
                        elif event.key in [pygame.K_8, pygame.K_KP8]:
                            board.sketch(8)
                        elif event.key in [pygame.K_9, pygame.K_KP9]:
                            board.sketch(9)
                        elif event.key in [pygame.K_RETURN, pygame.K_KP_ENTER]:
                            board.place_number()
                            if board.is_full():
                                if board.check_board():
                                    state = "won"
                                else:
                                    state = "game_over"
                        elif event.key in [pygame.K_BACKSPACE, pygame.K_DELETE]:
                            board.clear()

                    if event.key == pygame.K_UP:
                        board.move_selection(-1, 0)
                    elif event.key == pygame.K_DOWN:
                        board.move_selection(1, 0)
                    elif event.key == pygame.K_LEFT:
                        board.move_selection(0, -1)
                    elif event.key == pygame.K_RIGHT:
                        board.move_selection(0, 1)

        elif state == "won":
            buttons = draw_game_won_screen(SCREEN)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    clicked = get_clicked_button(buttons, event.pos)
                    if clicked == "exit":
                        pygame.quit()
                        sys.exit()

        elif state == "game_over":
            buttons = draw_game_over_screen(SCREEN)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    clicked = get_clicked_button(buttons, event.pos)
                    if clicked == "restart":
                        state = "start"

        pygame.display.update()

if __name__ == "__main__":
    main()