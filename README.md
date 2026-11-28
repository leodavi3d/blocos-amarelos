# Blocos Amarelos

**Block-Breaking Arcade Game | IFRJ 2026.2**

Projeto acadêmico desenvolvido por **Léo Davi (@leodavi3d)** utilizando Python e Pygame, como parte da disciplina de Programação de Jogos 2D do Curso Superior de Tecnologia em Jogos Digitais do IFRJ — Campus Engenheiro Paulo de Frontin.

## Jogar

- [Jogar online](https://leodavi3d.github.io/blocos-amarelos/)
- [Download para Windows](https://github.com/leodavi3d/blocos-amarelos/releases/download/v1.0.0/BlocosAmarelos-v1.0.0.exe)


## Gameplay

![Gameplay](docs/gameplay.gif)

## Sobre o jogo

Blocos Amarelos é um jogo de arcade inspirado na mecânica clássica de Breakout, com elementos de movimentação progressiva dos obstáculos.

O jogador controla uma base horizontal e deve rebater a bola para destruir todos os blocos amarelos, impedindo que ela ultrapasse o limite inferior da tela.

## Características

- 15 blocos amarelos distribuídos em três fileiras.
- Movimentação horizontal e descida progressiva dos blocos.
- Cinco ângulos de rebatimento da bola na base.
- Sistema de colisões e pontuação.
- 10 pontos por bloco destruído.
- Telas de início, vitória e Game Over.
- Resolução original de 1000 × 600 pixels.
- Execução a 60 FPS.
- Física de rebatimento influenciada pelo ponto de impacto.
- Influência da movimentação dos blocos na trajetória da bola.
- Condição de derrota por avanço dos blocos.

## Controles

| Tecla | Ação |
|---|---|
| A | Mover para a esquerda |
| D | Mover para a direita |
| Enter | Iniciar ou reiniciar a partida |

## Tecnologias

- Python 3.12.10
- Pygame 2.6.1
- Programação orientada a objetos

## Estrutura do projeto

```text
blocos-amarelos/
├── game/
│   ├── __init__.py
│   ├── bloco.py
│   ├── bola.py
│   └── player.py
├── docs/
├── main.py
├── requirements.txt
├── BlocosAmarelos.spec
├── CHANGELOG.md
├── README.md
└── .gitignore
```

## Executando o projeto

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute o jogo:

```bash
python main.py
```

## Conceitos aplicados

- Programação orientada a objetos.
- Estruturas condicionais.
- Laços de repetição.
- Listas e gerenciamento de objetos.
- Detecção de colisões.
- Controle de estados.
- Eventos de teclado.
- Loop principal de jogo.

## Informações acadêmicas

| Informação | Descrição |
|---|---|
| Desenvolvimento | Leonardo Davi Santos |
| Instituição | IFRJ |
| Campus | Engenheiro Paulo de Frontin |
| Curso | CST em Jogos Digitais |
| Disciplina | Programação de Jogos 2D |
| Professor | André Brazil |
| Período | 2026.2 |

## Versionamento

**Versão: 1.0.1**

Consulte o [CHANGELOG](CHANGELOG.md) para acompanhar o histórico de alterações.

## Autor

**Léo Davi — @leodavi3d**

- [GitHub](https://github.com/leodavi3d)
- [Portfólio](https://leodavi3d.github.io/)

---

Projeto desenvolvido para fins acadêmicos, educacionais e de portfólio.