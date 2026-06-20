import pygame
import random

CINZA = (140, 130, 120)
BEGE = (220, 210, 190)
VERDE = (80, 160, 80)
VERMELHO = (190, 50, 50)
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
MARROM = (50, 40, 30)

LARGURA_CARTA = 120
ALTURA_CARTA = 100

CAMINHO_SOM_VIRAR_CARTA = "assets/sons/som_ao_virar_carta.mp3"
_som_virar_carta = None


def _obter_som_virar_carta():
    """Carrega o som de virar carta uma única vez (lazy load)."""
    global _som_virar_carta
    if _som_virar_carta is None:
        try:
            _som_virar_carta = pygame.mixer.Sound(CAMINHO_SOM_VIRAR_CARTA)
        except pygame.error:
            _som_virar_carta = False  
    return _som_virar_carta


class Carta:
    def __init__(self, id_par, texto, x, y):
        self.id_par = id_par
        self.texto = texto
        self.x = x
        self.y = y
        self.rect = pygame.Rect(x, y, LARGURA_CARTA, ALTURA_CARTA)

        self.virada = False
        self.combinada = False
        self.erro = False

    def desenhar(self, tela, fonte):
        if self.combinada:
            cor = VERDE
        elif self.erro:
            cor = VERMELHO
        elif self.virada:
            cor = BEGE
        else:
            cor = CINZA

        pygame.draw.rect(tela, cor, self.rect, border_radius=8)
        pygame.draw.rect(tela, MARROM, self.rect, 3, border_radius=8)

        if self.virada or self.combinada:
            self._desenhar_texto(tela, fonte)
        else:
            self._desenhar_verso(tela, fonte)

    def _desenhar_texto(self, tela, fonte):
        linhas = self.texto.split("\n")
        altura_total = len(linhas) * fonte.get_linesize()
        y_ini = self.rect.centery - altura_total // 2

        for i, linha in enumerate(linhas):
            surf = fonte.render(linha, True, PRETO)
            x = self.rect.centerx - surf.get_width() // 2
            y = y_ini + i * fonte.get_linesize()
            tela.blit(surf, (x, y))

    def _desenhar_verso(self, tela, fonte):
        surf = fonte.render("?", True, MARROM)
        x = self.rect.centerx - surf.get_width() // 2
        y = self.rect.centery - surf.get_height() // 2
        tela.blit(surf, (x, y))

    def clicada(self, pos_mouse):
        return self.rect.collidepoint(pos_mouse)

    def virar(self):
        if not self.combinada:
            self.virada = True
            som = _obter_som_virar_carta()
            if som:
                som.play()

    def esconder(self):
        self.virada = False
        self.erro = False


class Tabuleiro:
    def __init__(self, dados_fase):
        self.cartas = []
        self.selecionadas = []
        self.bloqueado = False
        self.timer_erro = 0

        self._montar_grade(dados_fase["pares"])

    def _montar_grade(self, pares):
        lista = []
        for par in pares:
            lista.append(Carta(par["id_par"], par["carta_a"], 0, 0))
            lista.append(Carta(par["id_par"], par["carta_b"], 0, 0))

        random.shuffle(lista)

        colunas = 5
        espaco_h = 10
        espaco_v = 10
        margem_x = 30
        margem_y = 130

        for i, carta in enumerate(lista):
            col = i % colunas
            lin = i // colunas
            carta.x = margem_x + col * (LARGURA_CARTA + espaco_h)
            carta.y = margem_y + lin * (ALTURA_CARTA + espaco_v)
            carta.rect = pygame.Rect(carta.x, carta.y, LARGURA_CARTA, ALTURA_CARTA)

        self.cartas = lista

    def processar_clique(self, pos_mouse):
        if self.bloqueado:
            return None
        if len(self.selecionadas) >= 2:
            return None

        for carta in self.cartas:
            if carta.combinada or carta.virada:
                continue
            if carta.clicada(pos_mouse):
                carta.virar()
                self.selecionadas.append(carta)

                if len(self.selecionadas) == 2:
                    return self._verificar_par()

                return None

        return None

    def _verificar_par(self):
        carta_a = self.selecionadas[0]
        carta_b = self.selecionadas[1]

        if carta_a.id_par == carta_b.id_par:
            carta_a.combinada = True
            carta_b.combinada = True
            self.selecionadas = []

            todas = all(c.combinada for c in self.cartas)
            if todas:
                return "fase_completa"
            return "acerto"
        else:
            carta_a.erro = True
            carta_b.erro = True
            self.bloqueado = True
            self.timer_erro = 0
            return "erro"

    def atualizar(self, dt, tempo_mostrar_errado):
        if not self.bloqueado:
            return

        self.timer_erro += dt
        if self.timer_erro >= tempo_mostrar_errado:
            for carta in self.selecionadas:
                carta.esconder()
            self.selecionadas = []
            self.bloqueado = False
            self.timer_erro = 0

    def revelar_todas(self):
        for carta in self.cartas:
            carta.virada = True

    def esconder_todas(self):
        for carta in self.cartas:
            if not carta.combinada:
                carta.esconder()

    def desenhar(self, tela, fonte):
        for carta in self.cartas:
            carta.desenhar(tela, fonte)