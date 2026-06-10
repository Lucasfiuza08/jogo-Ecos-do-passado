from src.config import (
    LARGURA_TELA, ALTURA_TELA, FPS,
)
 
AMARELO  = (212, 175,  55)
BRANCO   = (255, 255, 255)
CINZA_ESC= (30,  30,  30)
CINZA_MED= (80,  80,  80)
CINZA_CLR= (180, 180, 180)
VERMELHO = (180,  40,  40)
 
 
# ─── Funções auxiliares de desenho ───────────────────────────────────────────
 
def desenhar_linha_decorativa(tela, y):
    """
    Desenha uma linha horizontal dourada para separar seções da tela.
    Recebe a tela e a posição vertical (y) onde a linha será desenhada.
    """
    import pygame
    pygame.draw.line(tela, AMARELO, (80, y), (LARGURA_TELA - 80, y), 1)
 
 
def desenhar_titulo(tela, fonte_grande, fonte_pequena):
    """
    Desenha o título 'ECOS DO PASSADO' e o subtítulo centralizados.
    Recebe a tela e duas fontes: uma grande para o título e uma pequena para o subtítulo.
    """
    surf_titulo = fonte_grande.render("ECOS DO PASSADO", True, AMARELO)
    tela.blit(surf_titulo, (LARGURA_TELA // 2 - surf_titulo.get_width() // 2, 90))
 
    surf_sub = fonte_pequena.render("— Um jogo de memória e dedução —", True, CINZA_CLR)
    tela.blit(surf_sub, (LARGURA_TELA // 2 - surf_sub.get_width() // 2, 148))
 
 
def desenhar_botao(tela, rect, texto, fonte, hover=False):
    """
    Desenha um botão retangular com borda dourada.
    - hover=True: fundo mais claro (mouse em cima)
    - hover=False: fundo escuro (estado normal)
    Retorna o rect para ser usado na detecção de clique.
    """
    import pygame
    cor_fundo = CINZA_MED if hover else (40, 40, 40)
    pygame.draw.rect(tela, cor_fundo, rect, border_radius=6)
    pygame.draw.rect(tela, AMARELO,   rect, width=2, border_radius=6)
 
    cor_texto = AMARELO if hover else BRANCO
    surf = fonte.render(texto, True, cor_texto)
    x = rect.centerx - surf.get_width()  // 2
    y = rect.centery - surf.get_height() // 2
    tela.blit(surf, (x, y))
    return rect
 
 
# ─── Telas ───────────────────────────────────────────────────────────────────
 
def tela_menu(tela, relogio):
    """
    Tela inicial com os botões JOGAR, RANKING e SAIR.
    Retorna uma string indicando o que o jogador escolheu:
      "jogar"   -> iniciar o jogo
      "ranking" -> ver o ranking
      "sair"    -> fechar o programa
    """
    import pygame
 
    fonte_grande  = pygame.font.SysFont("serif", 38, bold=True)
    fonte_media   = pygame.font.SysFont("serif", 24)
    fonte_pequena = pygame.font.SysFont("serif", 17)
 
    # Cada tupla: (texto do botão, valor retornado ao clicar)
    opcoes = [
        ("JOGAR",   "jogar"),
        ("RANKING", "ranking"),
        ("SAIR",    "sair"),
    ]
 
    while True:
        relogio.tick(FPS)
        pos_mouse = pygame.mouse.get_pos()
 
        tela.fill(CINZA_ESC)
        desenhar_titulo(tela, fonte_grande, fonte_pequena)
        desenhar_linha_decorativa(tela, 185)
 
        # Desenha os botões centralizados
        rects = []
        for i, (texto, _) in enumerate(opcoes):
            r = pygame.Rect(LARGURA_TELA // 2 - 110, 230 + i * 75, 220, 50)
            hover = r.collidepoint(pos_mouse)
            desenhar_botao(tela, r, texto, fonte_media, hover)
            rects.append(r)
 
        # Rodapé informativo
        rodape = fonte_pequena.render(
            "Pressione ESC a qualquer momento para voltar ao menu", True, CINZA_CLR
        )
        tela.blit(rodape, (LARGURA_TELA // 2 - rodape.get_width() // 2, ALTURA_TELA - 40))
 
        pygame.display.flip()
 
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                for i, (_, retorno) in enumerate(opcoes):
                    if rects[i].collidepoint(evento.pos):
                        return retorno
 
 
def tela_inserir_nome(tela, relogio):
    """
    Pede o nome do jogador após a vitória.
    Captura o que o jogador digita tecla por tecla.
    Retorna o nome digitado como string.
    """
    import pygame
 
    fonte_grande  = pygame.font.SysFont("serif", 38, bold=True)
    fonte_media   = pygame.font.SysFont("serif", 24)
    fonte_pequena = pygame.font.SysFont("serif", 17)
 
    nome = ""
 
    while True:
        relogio.tick(FPS)
        tela.fill(CINZA_ESC)
 
        surf = fonte_grande.render("CASO RESOLVIDO!", True, AMARELO)
        tela.blit(surf, (LARGURA_TELA // 2 - surf.get_width() // 2, 110))
 
        desenhar_linha_decorativa(tela, 165)
 
        inst = fonte_media.render("Digite seu nome para o ranking:", True, BRANCO)
        tela.blit(inst, (LARGURA_TELA // 2 - inst.get_width() // 2, 195))
 
        # Caixa de texto onde o nome aparece
        caixa = pygame.Rect(LARGURA_TELA // 2 - 160, 245, 320, 48)
        pygame.draw.rect(tela, (45, 45, 65), caixa, border_radius=6)
        pygame.draw.rect(tela, AMARELO, caixa, width=2, border_radius=6)
        surf_nome = fonte_media.render(nome + "|", True, BRANCO)
        tela.blit(surf_nome, (caixa.x + 12, caixa.y + 10))
 
        dica = fonte_pequena.render("ENTER para confirmar", True, CINZA_CLR)
        tela.blit(dica, (LARGURA_TELA // 2 - dica.get_width() // 2, 310))
 
        pygame.display.flip()
 
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "Anônimo"
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    return nome or "Anônimo"
                elif evento.key == pygame.K_BACKSPACE:
                    # Apaga a última letra digitada
                    nome = nome[:-1]
                elif len(nome) < 20 and evento.unicode.isprintable():
                    # Adiciona a letra (máximo 20 caracteres)
                    nome += evento.unicode
 
 
def tela_vitoria(tela, relogio, nome, tempo_gasto, erros, fase_idx, total_fases):
    """
    Tela exibida ao vencer uma fase.
    Mostra o resumo (tempo e erros) e botões de navegação.
    Retorna:
      "proxima" -> avançar para a próxima fase
      "ranking" -> ver o ranking
      "menu"    -> voltar ao menu
      "sair"    -> fechar o programa
    """
    import pygame
    from src.dados import formatar_tempo   # função que converte segundos em MM:SS
 
    fonte_grande = pygame.font.SysFont("serif", 38, bold=True)
    fonte_media  = pygame.font.SysFont("serif", 24)
 
    ha_proxima = fase_idx + 1 < total_fases
    opcoes = []
    if ha_proxima:
        opcoes.append(("PRÓXIMA FASE", "proxima"))
    opcoes.append(("VER RANKING",  "ranking"))
    opcoes.append(("MENU INICIAL", "menu"))
 
    while True:
        relogio.tick(FPS)
        pos_mouse = pygame.mouse.get_pos()
        tela.fill(CINZA_ESC)
 
        surf = fonte_grande.render(f"PARABÉNS, {nome.upper()}!", True, AMARELO)
        tela.blit(surf, (LARGURA_TELA // 2 - surf.get_width() // 2, 80))
 
        desenhar_linha_decorativa(tela, 135)
 
        # Resumo da partida
        linhas = [
            f"Fase concluída : {fase_idx + 1} de {total_fases}",
            f"Tempo gasto    : {formatar_tempo(tempo_gasto)}",
            f"Erros cometidos: {erros}",
        ]
        for i, linha in enumerate(linhas):
            s = fonte_media.render(linha, True, BRANCO)
            tela.blit(s, (LARGURA_TELA // 2 - s.get_width() // 2, 160 + i * 44))
 
        desenhar_linha_decorativa(tela, 310)
 
        rects = []
        for i, (texto, _) in enumerate(opcoes):
            r = pygame.Rect(LARGURA_TELA // 2 - 120, 330 + i * 70, 240, 50)
            hover = r.collidepoint(pos_mouse)
            desenhar_botao(tela, r, texto, fonte_media, hover)
            rects.append(r)
 
        pygame.display.flip()
 
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                return "menu"
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                for i, (_, retorno) in enumerate(opcoes):
                    if rects[i].collidepoint(evento.pos):
                        return retorno
 
 
def tela_derrota(tela, relogio):
    """
    Tela exibida quando o tempo acaba.
    Retorna:
      "tentar"  -> repetir a mesma fase
      "menu"    -> voltar ao menu
      "sair"    -> fechar o programa
    """
    import pygame
 
    fonte_grande  = pygame.font.SysFont("serif", 38, bold=True)
    fonte_media   = pygame.font.SysFont("serif", 24)
    fonte_pequena = pygame.font.SysFont("serif", 17)
 
    opcoes = [
        ("TENTAR NOVAMENTE", "tentar"),
        ("MENU INICIAL",     "menu"),
    ]
 
    while True:
        relogio.tick(FPS)
        pos_mouse = pygame.mouse.get_pos()
        tela.fill(CINZA_ESC)
 
        surf = fonte_grande.render("TEMPO ESGOTADO", True, VERMELHO)
        tela.blit(surf, (LARGURA_TELA // 2 - surf.get_width() // 2, 110))
 
        desenhar_linha_decorativa(tela, 165)
 
        msg1 = fonte_media.render("O caso permanece sem solução...", True, CINZA_CLR)
        msg2 = fonte_pequena.render("As pistas se perderam no tempo.", True, CINZA_CLR)
        tela.blit(msg1, (LARGURA_TELA // 2 - msg1.get_width() // 2, 195))
        tela.blit(msg2, (LARGURA_TELA // 2 - msg2.get_width() // 2, 235))
 
        desenhar_linha_decorativa(tela, 275)
 
        rects = []
        for i, (texto, _) in enumerate(opcoes):
            r = pygame.Rect(LARGURA_TELA // 2 - 120, 300 + i * 75, 240, 50)
            hover = r.collidepoint(pos_mouse)
            # Botões de derrota têm borda vermelha
            pygame.draw.rect(tela, CINZA_MED if hover else (40, 40, 40), r, border_radius=6)
            pygame.draw.rect(tela, VERMELHO, r, width=2, border_radius=6)
            cor_txt = VERMELHO if hover else BRANCO
            s = fonte_media.render(texto, True, cor_txt)
            tela.blit(s, (r.centerx - s.get_width() // 2, r.centery - s.get_height() // 2))
            rects.append(r)
 
        pygame.display.flip()
 
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                return "menu"
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                for i, (_, retorno) in enumerate(opcoes):
                    if rects[i].collidepoint(evento.pos):
                        return retorno
 
 
def tela_ranking(tela, relogio):
    """
    Tela que exibe o ranking salvo em arquivo.
    Retorna "menu" ao clicar em Voltar ou pressionar ESC.
    """
    import pygame
    from src.dados import carregar_ranking, formatar_tempo
 
    fonte_grande  = pygame.font.SysFont("serif", 38, bold=True)
    fonte_media   = pygame.font.SysFont("serif", 24)
    fonte_pequena = pygame.font.SysFont("serif", 17)
 
    while True:
        relogio.tick(FPS)
        pos_mouse = pygame.mouse.get_pos()
        tela.fill(CINZA_ESC)
 
        # Título
        surf = fonte_grande.render("── RANKING ──", True, AMARELO)
        tela.blit(surf, (LARGURA_TELA // 2 - surf.get_width() // 2, 50))
 
        desenhar_linha_decorativa(tela, 105)
 
        # Cabeçalho da tabela
        cab = fonte_pequena.render(
            f"{'#':<4} {'Nome':<20} {'Erros':<8} {'Tempo':<10} {'Fase'}",
            True, CINZA_CLR
        )
        tela.blit(cab, (80, 120))
        desenhar_linha_decorativa(tela, 145)
 
        # Entradas do ranking
        ranking = carregar_ranking()
        if not ranking:
            vazio = fonte_media.render("Nenhuma partida registrada ainda.", True, BRANCO)
            tela.blit(vazio, (LARGURA_TELA // 2 - vazio.get_width() // 2, 180))
        else:
            for i, entrada in enumerate(ranking):
                y = 158 + i * 32
                linha = (
                    f"{i+1:<4} "
                    f"{entrada['nome']:<20} "
                    f"{entrada['erros']:<8} "
                    f"{formatar_tempo(entrada['tempo']):<10} "
                    f"{entrada['fase']}"
                )
                # Primeiro lugar aparece em dourado
                cor = AMARELO if i == 0 else BRANCO
                s = fonte_pequena.render(linha, True, cor)
                tela.blit(s, (80, y))
 
        # Botão Voltar
        btn = pygame.Rect(LARGURA_TELA // 2 - 90, ALTURA_TELA - 65, 180, 46)
        hover = btn.collidepoint(pos_mouse)
        desenhar_botao(tela, btn, "VOLTAR", fonte_media, hover)
 
        pygame.display.flip()
 
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "menu"
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                return "menu"
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if btn.collidepoint(evento.pos):
                    return "menu"
def tela_selecao_fase(tela, relogio):
    import pygame
    from src.config import LARGURA_TELA, ALTURA_TELA, FPS
    from src.fases import FASES
    
    fonte_titulo = pygame.font.SysFont("serif", 36, bold=True)
    fonte_opcao  = pygame.font.SysFont("serif", 24)
    
    selecionado = 0
    opcoes = [fase["nome"] for fase in FASES] + ["Voltar ao Menu"]
    
    while True:
        relogio.tick(FPS)
        tela.fill((74, 4, 12))
        
        titulo = fonte_titulo.render("SELECIONE O CASO", True, (212, 175, 55))
        tela.blit(titulo, (LARGURA_TELA // 2 - titulo.get_width() // 2, 80))
        
        for i, opcao in enumerate(opcoes):
            cor = (255, 255, 255) if i == selecionado else (150, 140, 120)
            txt = f"> {opcao} <" if i == selecionado else opcao
            surf = fonte_opcao.render(txt, True, cor)
            tela.blit(surf, (LARGURA_TELA // 2 - surf.get_width() // 2, 200 + i * 50))
        
        pygame.display.flip()
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    selecionado = (selecionado - 1) % len(opcoes)
                elif evento.key == pygame.K_DOWN:
                    selecionado = (selecionado + 1) % len(opcoes)
                elif evento.key == pygame.K_RETURN:
                    if selecionado == len(opcoes) - 1:
                        return "voltar"
                    return selecionado

def tela_detalhes_fase(tela, relogio, numero_fase):
    import pygame
    from src.config import LARGURA_TELA, ALTURA_TELA, FPS
    from src.fases import FASES
    
    fonte_titulo = pygame.font.SysFont("serif", 28, bold=True)
    fonte_opcao  = pygame.font.SysFont("serif", 24)
    
    nome_fase = FASES[numero_fase]["nome"]
    selecionado = 0
    opcoes = ["Jogar Fase", "Ver Ranking", "Voltar"]
    
    while True:
        relogio.tick(FPS)
        tela.fill((74, 4, 12))
        
        titulo = fonte_titulo.render(nome_fase, True, (212, 175, 55))
        tela.blit(titulo, (LARGURA_TELA // 2 - titulo.get_width() // 2, 80))
        
        for i, opcao in enumerate(opcoes):
            cor = (255, 255, 255) if i == selecionado else (150, 140, 120)
            txt = f"> {opcao} <" if i == selecionado else opcao
            surf = fonte_opcao.render(txt, True, cor)
            tela.blit(surf, (LARGURA_TELA // 2 - surf.get_width() // 2, 200 + i * 50))
        
        pygame.display.flip()
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    selecionado = (selecionado - 1) % len(opcoes)
                elif evento.key == pygame.K_DOWN:
                    selecionado = (selecionado + 1) % len(opcoes)
                elif evento.key == pygame.K_RETURN:
                    if selecionado == 0:
                        return "jogar"
                    elif selecionado == 1:
                        return "ranking"
                    elif selecionado == 2:
                        return "voltar"