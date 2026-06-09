FASE_1 = {
    "nome": "Caso 01 — A Mansão Blackwood",
    "tempo": 220,
    "pares": [
        {"id_par": 1, "carta_a": "Mordecai\n(mordomo)",    "carta_b": "Veneno no chá",          "narrativa": "Mordecai envenenou o chá às 21h..."},
        {"id_par": 2, "carta_a": "Lady Ashford",           "carta_b": "Testamento\nfalsificado", "narrativa": "Lady Ashford forjou o testamento para herdar a mansão..."},
        {"id_par": 3, "carta_a": "Coronel Hargrove",       "carta_b": "Jardim dos fundos",       "narrativa": "O Coronel estava escondido no jardim durante o crime..."},
        {"id_par": 4, "carta_a": "Dr. Pemberton",          "carta_b": "Frasco de morfina",       "narrativa": "O médico trouxe morfina que nunca chegou ao paciente..."},
        {"id_par": 5, "carta_a": "Carta anônima",          "carta_b": "Chantagem",               "narrativa": "Uma carta revelou que alguém era chanteado há meses..."},
        {"id_par": 6, "carta_a": "Relógio parado\n(21:47)","carta_b": "Hora do crime",           "narrativa": "O relógio quebrado marcou o exato momento do assassinato..."},
        {"id_par": 7, "carta_a": "Impressões\ndigitais",   "carta_b": "Salão de jantar",         "narrativa": "Digitais desconhecidas foram encontradas no candelabro..."},
        {"id_par": 8, "carta_a": "Herança de\n£50.000",    "carta_b": "Motivo principal",        "narrativa": "A enorme herança explica por que tantos tinham razão para agir..."},
    ]
}
 
FASES = [FASE_1]
 
 
def obter_fase(numero):
    if 0 <= numero < len(FASES):
        return FASES[numero]
    raise IndexError(f"Fase {numero} não existe. Total: {len(FASES)}")