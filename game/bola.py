import pygame

ROSA = (200, 0, 255)

class Bola:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.raio = 10
        self.cor = ROSA
        self.velocidade_x = 3
        self.velocidade_y = 4

    def Exibir(self, tela):
        pygame.draw.circle(
            tela,
            self.cor,
            (self.x, self.y),
             self.raio
        )

    def Mover(self):
        self.x = self.x + self.velocidade_x
        self.y = self.y + self.velocidade_y

    def VerificarParedes(self, largura):

        if self.x + self.raio >= largura:
            self.x = largura - self.raio
            self.velocidade_x = self.velocidade_x * - 1

        if self.x - self.raio <= 0:
            self.x = self.raio
            self.velocidade_x = self.velocidade_x * -1

        if self.y - self.raio <= 0:
            self.y = self.raio
            self.velocidade_y = self.velocidade_y * -1

    def VerificarPlayer(self, player):

        retangulo_bola = pygame.Rect(
            self.x - self.raio,
            self.y - self.raio,
            self.raio * 2,
            self.raio * 2
        )

        retangulo_player = pygame.Rect(
            player.x,
            player.y,
            player.largura,
            player.altura
        )

        if self.velocidade_y > 0:

            if retangulo_bola.colliderect(retangulo_player):

                if self.y + self.raio - self.velocidade_y <= player.y:

                    self.y = player.y - self.raio

                    centro_player = player.x + player.largura / 2

                    distancia = self.x - centro_player

                    if distancia < -30:
                        self.velocidade_x = -4
                        self.velocidade_y = -3

                    elif distancia < -10:
                        self.velocidade_x = -3
                        self.velocidade_y = -4

                    elif distancia <= 10:
                        self.velocidade_x = 0
                        self.velocidade_y = -5

                    elif distancia <= 30:
                        self.velocidade_x = 3
                        self.velocidade_y = -4

                    else:
                        self.velocidade_x = 4
                        self.velocidade_y = -3

    def VerificarBlocos(self, blocos):

        retangulo_bola = pygame.Rect(
            self.x - self.raio,
            self.y - self.raio,
            self.raio * 2,
            self.raio * 2
        )

        for bloco in blocos:

            retangulo_blocos = pygame.Rect(
                bloco.x,
                bloco.y,
                bloco.largura,
                bloco.altura
            )
            if retangulo_bola.colliderect(retangulo_blocos):

                self.velocidade_y = self.velocidade_y * -1

                blocos.remove(bloco)

                return True

        return False