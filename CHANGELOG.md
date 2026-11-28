# Changelog — Blocos Amarelos

Todas as alterações relevantes do projeto serão documentadas neste arquivo.

## [1.0.0] — 2026-11-28

### Added — Adicionado

- Sistema de movimentação da base pelas teclas A e D.
- Sistema de movimentação e colisão da bola.
- Blocos com movimentação horizontal e descida progressiva.
- Sistema de pontuação.
- Cinco ângulos de rebatimento na base.
- Estados de início, vitória e Game Over.
- Reinício da partida pela tecla Enter.
- Créditos permanentes de autoria durante a gameplay.
- Identificação acadêmica IFRJ 2026.2.
- Documentação técnica do projeto.
- Compatibilidade multiplataforma com asyncio.
- Exportação Web utilizando Pygbag.
- Distribuição Windows utilizando PyInstaller.
- Publicação no GitHub Pages.

### Changed — Alterado

- Padronização do nome oficial para Blocos Amarelos.
- Reorganização das classes na pasta `game`.
- Personalização do título da janela.
- Padronização das configurações do PyInstaller.
- Organização da estrutura de arquivos.

### Fixed — Corrigido

- Correção do rebatimento vertical da bola ao colidir com os blocos.

### Removed — Removido

- Arquivos temporários do repositório.
- Configurações locais da IDE no versionamento.
- Executáveis antigos do histórico principal.
- Utilização do nome provisório Paredao.

## [1.0.1] — 2026-11-28

### Added — Adicionado

- Influência do ponto de impacto na trajetória da bola.
- Influência da velocidade horizontal dos blocos no rebatimento.
- Diferenciação entre colisões laterais e verticais.
- Condição de derrota quando os blocos alcançam a altura da base.

### Changed — Alterado

- Aprimoramento da física das colisões.
- Normalização da velocidade resultante da bola.
- Melhoria da precisão na detecção de colisões com a base.
- Reequilíbrio da dificuldade e da jogabilidade.

### Fixed — Corrigido

- Possibilidade de vencer sem movimentar a base.
- Trajetória exclusivamente vertical após colisões com blocos.
- Bola atravessando a base devido à perda de precisão decimal.
- Blocos ultrapassando os limites inferiores da área de jogo.