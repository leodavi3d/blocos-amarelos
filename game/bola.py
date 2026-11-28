import pygame
import math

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

        if self.velocidade_y > 0:

            fundo_bola = self.y + self.raio
            fundo_anterior = fundo_bola - self.velocidade_y

            # Verifica o cruzamento da superficie da base
            if fundo_anterior <= player.y <= fundo_bola:

                # Verifica a sobreposicao horizontal
                if (
                    self.x + self.raio > player.x
                    and self.x - self.raio < player.x + player.largura
                ):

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

    def VerificarBlocos(self, blocos, velocidade_bloco_x):

        retangulo_bola = pygame.Rect(
            self.x - self.raio,
            self.y - self.raio,
            self.raio * 2,
            self.raio * 2
        )

        for bloco in blocos:

            retangulo_bloco = pygame.Rect(
                bloco.x,
                bloco.y,
                bloco.largura,
                bloco.altura
            )

            if retangulo_bola.colliderect(retangulo_bloco):

                centro_x = bloco.x + bloco.largura / 2
                centro_y = bloco.y + bloco.altura / 2

                sobreposicao_x = (
                    self.raio + bloco.largura / 2
                    - abs(self.x - centro_x)
                )

                sobreposicao_y = (
                    self.raio + bloco.altura / 2
                    - abs(self.y - centro_y)
                )

                # Colisao lateral
                if sobreposicao_x < sobreposicao_y:

                    velocidade_x = (
                        2 * velocidade_bloco_x
                        - self.velocidade_x
                    )

                    intensidade = max(
                        1.5, min(4.0, abs(velocidade_x))
                    )

                    if self.x < centro_x:
                        self.velocidade_x = -intensidade
                    else:
                        self.velocidade_x = intensidade

                    sinal_y = -1 if self.velocidade_y < 0 else 1

                # Colisao superior ou inferior
                else:

                    impacto = (
                        (self.x - centro_x)
                        / (bloco.largura / 2 + self.raio)
                    )

                    impacto = max(-1, min(1, impacto))

                    velocidade_x = (
                        self.velocidade_x * 0.35
                        + impacto * 3
                        + velocidade_bloco_x * 0.6
                    )

                    velocidade_x = max(
                        -4.0, min(4.0, velocidade_x)
                    )

                    # Impede trajetoria exclusivamente vertical
                    if abs(velocidade_x) < 1.5:

                        referencia = (
                            velocidade_x
                            or velocidade_bloco_x
                            or self.velocidade_x
                            or 1
                        )

                        if referencia < 0:
                            velocidade_x = -1.5
                        else:
                            velocidade_x = 1.5

                    self.velocidade_x = velocidade_x

                    sinal_y = -1 if self.y < centro_y else 1

                # Preserva a velocidade total da bola
                self.velocidade_y = sinal_y * math.sqrt(
                    25 - self.velocidade_x ** 2
                )

                blocos.remove(bloco)

                return True

        return False