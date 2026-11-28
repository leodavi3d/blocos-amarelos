import pygame

VERMELHO = (255, 30, 30)

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.largura = 100
        self.altura = 20
        self.cor = VERMELHO
        self.velocidade_x = 6

    def Exibir(self, tela):
        pygame.draw.rect(
            tela,
            self.cor,
            (self.x, self.y, self.largura, self.altura),
            border_radius=10
        )

    def Mover(self, teclas,     largura_tela):

        if teclas[pygame.K_a]:
            self.x = self.x - self.velocidade_x

        elif teclas[pygame.K_d]:
            self.x = self.x + self.velocidade_x

        if self.x < 0:
            self.x = 0

        if self.x + self.largura > largura_tela:
            self.x = largura_tela - self.largura