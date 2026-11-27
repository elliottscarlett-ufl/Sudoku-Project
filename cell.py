
import pygame


class Cell:
    #setting up parameters 
    def __init__(self, value, row, col, screen):
        self.value = value
        self.row = row
        self.col = col
        self.screen = screen
        self.sketched_value = 0
        self.selected = False

        # this is so og puzzle #s cant be edited 
        self.fixed = value != 0

        # matching the boad dimensions 
        self.width = screen.get_width() / 9
        self.height = self.width

    # were setting the permanent value of the cell 
    def set_cell_value(self, value):
        if not self.fixed:
            self.value = value

    # were settingt he temporoary guess oft he cell 
    def set_sketched_value(self, value):
        if not self.fixed:
            self.sketched_value = value

    # were drawing both the cell and its contents 
    def draw(self):
        x = int(self.col * self.width)
        y = int(self.row * self.height)
        w = int((self.col + 1) * self.width) - x
        h = int((self.row + 1) * self.height) - y
        size = min(w, h)

        # the number is only displayed if it is not a zero
        if self.value != 0:

            # using arial font :)
            font = pygame.font.SysFont("arial", max(12, int(size * 0.55)))

            # purple 
            color = (0, 0, 0) if self.fixed else (128, 0, 128)

            number = font.render(str(self.value), True, color)

            self.screen.blit(
                number,
                number.get_rect(center=(x + w // 2, y + h // 2))
            )

        # only temporary guess 
        if self.sketched_value != 0:

            # arial latge guesses 
            font = pygame.font.SysFont("arial", max(10, int(size * 0.40)))

            number = font.render(
                str(self.sketched_value), True, (150, 150, 150)
            )

            self.screen.blit(number, (x + 7, y + 7))

        if self.selected:

            pygame.draw.rect(
                self.screen,
                (220, 20, 60),
                (x + 2, y + 2, w - 4, h - 4),
                5
            )
