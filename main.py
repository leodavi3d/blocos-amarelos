import asyncio
import pygame
from game.bloco import Bloco
from game.bola import Bola
from game.player import Player

async def main():
    pygame.init()

    LARGURA = 1000
    ALTURA = 600
    AZUL = (49, 78, 120)

    tela = pygame.display.set_mode((LARGURA, ALTURA))
    pygame.display.set_caption("BLOCOS AMARELOS | Developed by @leodavi3d | IFRJ 2026.2")

    relogio = pygame.time.Clock()
    fonte = pygame.font.Font(None, 36)
    fonte_grande = pygame.font.Font(None, 60)
    fonte_creditos = pygame.font.Font(None, 20)

    bola = Bola(500, 300)
    bola.velocidade_x = 0
    bola.velocidade_y = 5

    player = Player(450, 550)

    blocos = []

    for linha in range(3):
        for coluna in range(5):
            x = 250 + coluna * 100
            y = 100 + linha * 50

            novo_bloco = Bloco(x, y)
            blocos.append(novo_bloco)

    direcao = 1
    velocidade_blocos = 2
    pontos = 0

    estado = "inicio"
    jogando = True

    while jogando:

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                jogando = False

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:

                    if estado == "inicio":
                        estado = "jogando"

                    elif estado == "fim" or estado == "vitoria":

                        bola = Bola(500, 300)
                        bola.velocidade_x = 0
                        bola.velocidade_y = 5

                        player = Player(450, 550)

                        blocos = []

                        for linha in range(3):
                            for coluna in range(5):
                                x = 250 + coluna * 100
                                y = 100 + linha * 50

                                novo_bloco = Bloco(x, y)
                                blocos.append(novo_bloco)

                        direcao = 1
                        pontos = 0

                        estado = "jogando"

        if estado == "jogando":

            teclas = pygame.key.get_pressed()
            player.Mover(teclas, LARGURA)

            encostou = False

            for bloco in blocos:

                if direcao == 1:
                    if bloco.x + bloco.largura + velocidade_blocos > LARGURA:
                        encostou = True

                else:
                    if bloco.x - velocidade_blocos < 0:
                        encostou = True

            if encostou:
                direcao = direcao * -1

                for bloco in blocos:
                    bloco.Mover(0, bloco.altura)

            else:
                for bloco in blocos:
                    bloco.Mover(direcao * velocidade_blocos, 0)

            bola.Mover()
            bola.VerificarParedes(LARGURA)
            bola.VerificarPlayer(player)

            if encostou:
                velocidade_bloco_x = 0
            else:
                velocidade_bloco_x = direcao * velocidade_blocos

            if bola.VerificarBlocos(blocos, velocidade_bloco_x):
                pontos = pontos + 10

            if bola.y - bola.raio > ALTURA:
                estado = "fim"

            # Game Over caso os blocos alcancem a base
            for bloco in blocos:
                if bloco.y + bloco.altura >= player.y:
                    estado = "fim"
                    break

            if len(blocos) == 0:
                estado = "vitoria"

        tela.fill(AZUL)

        for bloco in blocos:
            bloco.Exibir(tela)

        bola.Exibir(tela)
        player.Exibir(tela)

        texto_pontos = fonte.render(
            "Pontos: " + str(pontos),
            True,
            (255, 255, 255)
        )

        tela.blit(texto_pontos, (20, 20))


        if estado == "inicio":
            mensagem = "Pressione ENTER para iniciar"

        elif estado == "fim":
            mensagem = "GAME OVER"

        elif estado == "vitoria":
            mensagem = "VOCE VENCEU!"

        else:
            mensagem = ""

        texto = fonte_grande.render(
            mensagem,
            True,
            (255, 255, 255)
        )

        posicao_x = (LARGURA - texto.get_width()) / 2
        posicao_y = ALTURA / 2

        tela.blit(texto, (posicao_x, posicao_y))

        # Creditos de autoria

        creditos = fonte_creditos.render(
            "BLOCOS AMARELOS | Developed by @leodavi3d | IFRJ 2026.2",
            True,
            (255, 255, 255)
        )

        tela.blit(
            creditos,
            (
                (LARGURA - creditos.get_width()) // 2,
                ALTURA - creditos.get_height() - 8
            )
        )

        pygame.display.update()
        relogio.tick(60)
        await asyncio.sleep(0)

    pygame.quit()


asyncio.run(main())