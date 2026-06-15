import pygame
import os

def pegar_sprite(local_arquivo, x, y, width, height, scale=1):
    """Corta um único elemento de uma spritesheet BMP e remove o fundo."""
    sheet = pygame.image.load(local_arquivo).convert()
    image = pygame.Surface((width, height))
    image.blit(sheet, (0, 0), (x, y, width, height))
    cor_do_fundo = image.get_at((0, 0))
    image.set_colorkey(cor_do_fundo)
    if scale != 1:
        novo_largura = int(width * scale)
        novo_altura  = int(height * scale)
        image = pygame.transform.scale(image, (novo_largura, novo_altura))
    return image


# ─────────────────────────────────────────────────────────────────────────────
# FUNÇÃO NOVA — para imagens PNG avulsas (fundo, cartas, etc.)
# Use essa para qualquer PNG que não seja spritesheet.
# ─────────────────────────────────────────────────────────────────────────────

def carregar_png(nome_arquivo, largura=None, altura=None):
    """
    Carrega um PNG da pasta src/sprites/ e redimensiona se necessário.
    Use convert_alpha() para PNGs com transparência (cartas).
    Use convert() para PNGs sem transparência (fundo de tela).

    Exemplos de uso:
        fundo  = carregar_png("tela_fundo.png", 800, 600)
        frente = carregar_png("carta_frente.png", 120, 100)
        verso  = carregar_png("carta_verso.png",  120, 100)
    """
    caminho = os.path.join("src", "sprites", nome_arquivo)
    try:
        img = pygame.image.load(caminho).convert_alpha()
        if largura and altura:
            img = pygame.transform.scale(img, (largura, altura))
        return img
    except Exception as e:
        print(f"[sprites] Erro ao carregar '{nome_arquivo}': {e}")
        return None


def carregar_fundo(nome_arquivo, largura, altura):
    """
    Carrega um PNG de fundo (sem transparência) e redimensiona para a tela.
    Mais rápido que convert_alpha() para imagens de fundo.

    Exemplo de uso:
        bg = carregar_fundo("tela_fundo.png", LARGURA_TELA, ALTURA_TELA)

    ← COLOQUE "tela_fundo.png" em src/sprites/
    """
    caminho = os.path.join("src", "sprites", nome_arquivo)
    try:
        img = pygame.image.load(caminho).convert()
        img = pygame.transform.scale(img, (largura, altura))
        return img
    except Exception as e:
        print(f"[sprites] Erro ao carregar fundo '{nome_arquivo}': {e}")
        return None


