import json
import os
from src.config import ARQUIVO_RANKING
 
 
def salvar_recorde(caminho_arquivo, pontuacao):
    """Salva a pontuação recorde em arquivo texto."""
    with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
        arquivo.write(str(pontuacao))
 
 
def carregar_recorde(caminho_arquivo):
    """Carrega o recorde salvo; retorna 0 se não existir valor válido."""
    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read().strip()
            if conteudo == "":
                return 0
            return int(conteudo)
    except FileNotFoundError:
        return 0
 
 
def formatar_tempo(segundos):
    """Converte segundos em string MM:SS. Ex: 90 -> '01:30'"""
    m = segundos // 60
    s = segundos % 60
    return f"{m:02d}:{s:02d}"
 
 
def carregar_ranking():
    """Lê o ranking do arquivo JSON. Retorna lista vazia se não existir."""
    if not os.path.exists(ARQUIVO_RANKING):
        return []
    try:
        with open(ARQUIVO_RANKING, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []
 
 
def salvar_entrada(nome, tempo_segundos, erros, fase_concluida):
    """Adiciona entrada ao ranking, ordena e salva as 10 melhores."""
    ranking = carregar_ranking()
    ranking.append({
        "nome":  nome.strip() or "Anônimo",
        "tempo": tempo_segundos,
        "erros": erros,
        "fase":  fase_concluida,
    })
    ranking.sort(key=lambda e: (e["erros"], e["tempo"]))
    ranking = ranking[:10]
    os.makedirs(os.path.dirname(ARQUIVO_RANKING), exist_ok=True)
    with open(ARQUIVO_RANKING, "w", encoding="utf-8") as f:
        json.dump(ranking, f, ensure_ascii=False, indent=2)