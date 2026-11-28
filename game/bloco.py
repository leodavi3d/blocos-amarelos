import pygame

AMARELO = (230, 255, 0)

class Bloco:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.largura = 80
        self.altura = 30
        self.cor = AMARELO

    def Exibir(self, tela):
        pygame.draw.rect(
            tela,
            self.cor,
            (self.x, self.y, self.largura, self.altura),
            border_radius=15
        )

    def Mover(self, movimento_x, movimento_y):
        self.x = self.x + movimento_x
        self.y = self.y + movimento_y