import pygame
 
from src.config import (
    LARGURA_TELA,
    ALTURA_TELA,
    FPS,
    TITULO_JOGO,
    CAMINHO_RECORDE,
    CAMINHO_SPRITES,
    TEMPO_FASE_SEGUNDOS,
    PENALIDADE_ERRO,
    TEMPO_DICA_INICIAL,
)
from src.dados import (
    salvar_recorde,
    carregar_recorde,
    salvar_entrada,
    formatar_tempo,
)
from src.telas import (
    tela_menu,
    tela_vitoria,
    tela_derrota,
    tela_inserir_nome,
    tela_ranking,
)
from src.cartas import Tabuleiro
from src.fases import obter_fase, FASES
 
 
def rodar_fase(tela, relogio, numero_fase):
    """Executa uma fase completa do jogo de memória."""
    dados_fase = obter_fase(numero_fase)
 
    fonte_carta = pygame.font.SysFont("serif", 13)
    fonte_hud   = pygame.font.SysFont("serif", 20)
    fonte_narr  = pygame.font.SysFont("serif", 14)
 
    tela_introducao(tela, relogio, numero_fase)
    tabuleiro      = Tabuleiro(dados_fase)
    tempo_restante = float(dados_fase.get("tempo", TEMPO_FASE_SEGUNDOS))
    erros          = 0
    narrativas     = []
 
    dica_ativa = True
    timer_dica = 0.0
    tabuleiro.revelar_todas()
 
    rodando = True
    while rodando:
        dt = relogio.tick(FPS) / 1000.0
 
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                return {"resultado": "sair", "tempo_gasto": 0, "erros": erros}
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if not dica_ativa:
                    resultado = tabuleiro.processar_clique(evento.pos)
                    if resultado == "erro":
                        erros += 1
                        tempo_restante -= PENALIDADE_ERRO
                    elif resultado == "acerto":
                        _adicionar_narrativa(tabuleiro, dados_fase["pares"], narrativas)
                    elif resultado == "fase_completa":
                        _adicionar_narrativa(tabuleiro, dados_fase["pares"], narrativas)
                        tempo_gasto = int(dados_fase.get("tempo", TEMPO_FASE_SEGUNDOS) - tempo_restante)
                        return {"resultado": "vitoria", "tempo_gasto": tempo_gasto, "erros": erros}
 
        if dica_ativa:
            timer_dica += dt
            if timer_dica >= TEMPO_DICA_INICIAL:
                dica_ativa = False
                tabuleiro.esconder_todas()
        else:
            tempo_restante -= dt
            tabuleiro.atualizar(dt, 1.0)
            if tempo_restante <= 0:
                return {"resultado": "derrota", "tempo_gasto": int(dados_fase.get("tempo", TEMPO_FASE_SEGUNDOS)), "erros": erros}
 
        tela.fill((74, 4, 12))
        _desenhar_hud(tela, fonte_hud, dados_fase["nome"], tempo_restante, erros, dica_ativa)
        tabuleiro.desenhar(tela, fonte_carta)
        _desenhar_narrativa(tela, fonte_narr, narrativas)
        pygame.display.flip()
 
    return {"resultado": "sair", "tempo_gasto": 0, "erros": erros}
 
 
def _adicionar_narrativa(tabuleiro, pares, narrativas):
    ids_combinados = {c.id_par for c in tabuleiro.cartas if c.combinada}
    for par in pares:
        if par["id_par"] in ids_combinados and par["narrativa"] not in narrativas:
            narrativas.append(par["narrativa"])
 
 
def _desenhar_hud(tela, fonte, nome_fase, tempo_restante, erros, dica_ativa):
    pygame.draw.rect(tela, (42, 2, 8), (0, 0, LARGURA_TELA, 90))
    pygame.draw.line(tela, (212, 175, 55), (0, 90), (LARGURA_TELA, 90), 1)
 
    surf = fonte.render(nome_fase, True, (212, 175, 55))
    tela.blit(surf, (20, 12))
 
    secs = max(0, int(tempo_restante))
    cor_tempo = (220, 60, 60) if tempo_restante < 30 else (255, 255, 255)
    surf_tempo = fonte.render(f"Tempo: {formatar_tempo(secs)}", True, cor_tempo)
    tela.blit(surf_tempo, (20, 55))
 
    surf_erros = fonte.render(f"Erros: {erros}", True, (255, 255, 255))
    tela.blit(surf_erros, (180, 55))
 
    if dica_ativa:
        surf_dica = fonte.render("[ MEMORIZE AS CARTAS! ]", True, (212, 175, 55))
        tela.blit(surf_dica, (LARGURA_TELA // 2 - surf_dica.get_width() // 2, 55))
 
 
def _desenhar_narrativa(tela, fonte, narrativas):
    x = LARGURA_TELA - 200
    pygame.draw.rect(tela, (20, 20, 40), (x, 90, 200, ALTURA_TELA - 90))
    pygame.draw.line(tela, (212, 175, 55), (x, 90), (x, ALTURA_TELA), 1)
 
    titulo = fonte.render("DESCOBERTAS:", True, (212, 175, 55))
    tela.blit(titulo, (x + 8, 100))
 
    y = 122
    for frase in narrativas[-6:]:
        palavras = frase.split()
        linha = ""
        for palavra in palavras:
            teste = linha + palavra + " "
            if fonte.size(teste)[0] > 185:
                surf = fonte.render(linha.strip(), True, (255, 255, 255))
                tela.blit(surf, (x + 8, y))
                y += fonte.get_height() + 2
                linha = palavra + " "
            else:
                linha = teste
        if linha.strip():
            surf = fonte.render(linha.strip(), True, (255, 255, 255))
            tela.blit(surf, (x + 8, y))
            y += fonte.get_height() + 10
 
 
def executar_jogo():
    """Ponto de entrada do jogo. Gerencia menu, fases e telas de resultado."""
    pygame.init()
    tela    = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
    pygame.display.set_caption(TITULO_JOGO)
    relogio = pygame.time.Clock()
 
    fase_atual = 0
 
    while True:
        escolha = tela_menu(tela, relogio)
 
        if escolha == "sair":
            break
        elif escolha == "ranking":
            tela_ranking(tela, relogio)
            continue
 
        resultado = rodar_fase(tela, relogio, fase_atual)
 
        if resultado["resultado"] == "vitoria":
            nome = tela_inserir_nome(tela, relogio)
            salvar_entrada(nome, resultado["tempo_gasto"], resultado["erros"], fase_atual + 1)
            proxima = tela_vitoria(tela, relogio, nome, resultado["tempo_gasto"], resultado["erros"], fase_atual, len(FASES))
            if proxima == "proxima":
                fase_atual = min(fase_atual + 1, len(FASES) - 1)
            elif proxima == "ranking":
                tela_ranking(tela, relogio)
            elif proxima == "sair":
                break
 
        elif resultado["resultado"] == "derrota":
            decisao = tela_derrota(tela, relogio)
            if decisao == "sair":
                break
 
        elif resultado["resultado"] == "sair":
            continue
 
    pygame.quit()
 
 
def tela_introducao(tela, relogio, numero_fase):
    """
    Exibe a história do caso em múltiplas páginas antes de iniciar a fase.
    ENTER ou clique avança a página. Na última página começa o jogo.
    """
    import pygame
 
    historias = [
        {
            "titulo": "Caso 01 — A Mansão Blackwood",
            "paginas": [
                [
                    "Era uma noite de tempestade quando Lord Blackwood",
                    "foi encontrado morto em sua poltrona.",
                    "",
                    "O chá estava frio sobre a mesa.",
                    "O relógio da sala havia parado às 21h47.",
                    "",
                    "Ninguém ouviu nada. Ninguém viu nada.",
                    "Ou pelo menos... é o que dizem.",
                ],
                [
                    "Cinco pessoas estavam na mansão naquela noite:",
                    "",
                    "Mordecai, o mordomo de longa data,",
                    "com acesso a todos os cômodos da casa.",
                    "",
                    "Lady Ashford, sobrinha do lord,",
                    "que aguardava ansiosamente a leitura do testamento.",
                    "",
                    "O Coronel Hargrove, velho amigo da família,",
                    "que foi visto saindo ao jardim após o jantar.",
                ],
                [
                    "Dr. Pemberton, o médico particular do lord,",
                    "que trouxe um frasco de morfina naquela tarde.",
                    "",
                    "E uma carta anônima encontrada na lareira,",
                    "parcialmente queimada — alguém estava",
                    "sendo chanteado há meses.",
                    "",
                    "A herança de £50.000 dá motivo a todos.",
                    "Mas apenas um agiu.",
                ],
                [
                    "Sua missão: encontrar os pares de evidências",
                    "que revelam o que aconteceu naquela noite.",
                    "",
                    "Combine cada suspeito com seu segredo,",
                    "cada arma com seu local, cada motivo",
                    "com sua prova.",
                    "",
                    "Você terá alguns segundos para memorizar",
                    "as cartas antes de começar.",
                    "",
                    "Boa sorte, detetive.",
                ],
            ]
        },
    ]
 
    dados   = historias[min(numero_fase, len(historias) - 1)]
    paginas = dados["paginas"]
    pagina_atual = 0
 
    fonte_titulo = pygame.font.SysFont("serif", 24, bold=True)
    fonte_texto  = pygame.font.SysFont("serif", 17)
    fonte_dica   = pygame.font.SysFont("serif", 14)
 
    while True:
        relogio.tick(FPS)
        tela.fill((74, 4, 12))
 
        margem_x  = 100
        margem_y  = 55
        largura_q = LARGURA_TELA - margem_x * 2
        altura_q  = ALTURA_TELA  - margem_y * 2
 
        pygame.draw.rect(tela, (42, 2, 8),       (margem_x, margem_y, largura_q, altura_q), border_radius=10)
        pygame.draw.rect(tela, (212, 175, 55),   (margem_x, margem_y, largura_q, altura_q), width=2, border_radius=10)
 
        surf_titulo = fonte_titulo.render(dados["titulo"], True, (212, 175, 55))
        tela.blit(surf_titulo, (LARGURA_TELA // 2 - surf_titulo.get_width() // 2, margem_y + 22))
 
        pygame.draw.line(tela, (212, 175, 55),
                         (margem_x + 20, margem_y + 58),
                         (margem_x + largura_q - 20, margem_y + 58), 1)
 
        linhas = paginas[pagina_atual]
        for i, linha in enumerate(linhas):
            surf = fonte_texto.render(linha, True, (230, 220, 200))
            tela.blit(surf, (LARGURA_TELA // 2 - surf.get_width() // 2, margem_y + 75 + i * 28))
 
        eh_ultima = pagina_atual == len(paginas) - 1
        if eh_ultima:
            msg_rodape = "Pressione ENTER ou clique para começar"
        else:
            msg_rodape = f"ENTER ou clique para continuar  ({pagina_atual + 1}/{len(paginas)})"
 
        surf_dica = fonte_dica.render(msg_rodape, True, (150, 140, 120))
        tela.blit(surf_dica, (LARGURA_TELA // 2 - surf_dica.get_width() // 2, margem_y + altura_q - 30))
 
        pygame.display.flip()
 
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                if eh_ultima:
                    return
                else:
                    pagina_atual += 1
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if eh_ultima:
                    return
                else:
                    pagina_atual += 1