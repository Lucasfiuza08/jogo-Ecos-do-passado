FASE_1 = {
    "nome": "Caso 01 — A Mansão Blackwood",
    "tempo": 220,
    "introducao": {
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
                "sendo chantageado há meses.",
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
            ]
        ]
    },
    "pares": [
        {"id_par": 1, "carta_a": "Mordecai\n(mordomo)",    "carta_b": "Veneno no chá",          "narrativa": "Mordecai envenenou o chá às 21h..."},
        {"id_par": 2, "carta_a": "Lady Ashford",           "carta_b": "Testamento\nfalsificado", "narrativa": "Lady Ashford forjou o testamento para herdar a mansão..."},
        {"id_par": 3, "carta_a": "Coronel Hargrove",       "carta_b": "Jardim dos fundos",       "narrativa": "O Coronel estava escondido no jardim durante o crime..."},
        {"id_par": 4, "carta_a": "Dr. Pemberton",          "carta_b": "Frasco de morfina",       "narrativa": "O médico trouxe morfina que nunca chegou ao paciente..."},
        {"id_par": 5, "carta_a": "Carta anônima",          "carta_b": "Chantagem",               "narrativa": "Uma carta revelou que alguém era chantageado há meses..."},
        {"id_par": 6, "carta_a": "Relógio parado\n(21:47)","carta_b": "Hora do crime",           "narrativa": "O relógio quebrado marcou o exato momento do assassinato..."},
        {"id_par": 7, "carta_a": "Impressões\ndigitais",   "carta_b": "Salão de jantar",         "narrativa": "Digitais desconhecidas foram encontradas no candelabro..."},
        {"id_par": 8, "carta_a": "Herança de\n£50.000",    "carta_b": "Motivo principal",        "narrativa": "A enorme herança explica por que tantos tinham razão para agir..."},
    ]
}

FASE_2 = {
    "nome": "Caso 02 — O Expresso da Meia-Noite",
    "tempo": 200,
    "introducao": {
        "titulo": "Caso 02 — O Expresso da Meia-Noite",
        "paginas": [
            [
                "O trem a vapor rasgava as montanhas geladas.",
                "À meia-noite em ponto, as luzes do vagão de primeira",
                "classe piscaram e se apagaram por dez segundos.",
                "",
                "Quando a energia voltou, o bilheteiro imperial",
                "estava sem vida em sua cabine trancada.",
                "",
                "O cofre que transportava as joias da coroa",
                "estava escancarado... e vazio.",
            ],
            [
                "Três passageiros misteriosos viajavam naquele vagão:",
                "",
                "Madame Zhivago, a misteriosa viúva russa,",
                "carregando uma mala excessivamente pesada.",
                "",
                "O Professor Harrison, arqueólogo renomado,",
                "com arranhões recentes nos braços.",
                "",
                "E o próprio Maquinista, que afirma não ter",
                "saído da cabine de comando em nenhum momento.",
            ],
            [
                "Vasculhe as cabines para encontrar as pistas.",
                "",
                "Lembre-se: o trem não vai parar até o amanhecer,",
                "e o culpado ainda está a bordo.",
                "",
                "Encontre os pares corretos para solucionar este mistério.",
                "O tempo está correndo!",
            ]
        ]
    },
    "pares": [
        {"id_par": 1, "carta_a": "Madame Zhivago",         "carta_b": "Joias na mala",          "narrativa": "As joias roubadas estavam no fundo falso da mala de Zhivago."},
        {"id_par": 2, "carta_a": "Prof. Harrison",         "carta_b": "Corda de piano",         "narrativa": "Harrison usou uma corda de piano para atacar a vítima de surpresa."},
        {"id_par": 3, "carta_a": "Maquinista",             "carta_b": "Alavanca de luz",        "narrativa": "O maquinista sabotou os fusíveis para apagar as luzes."},
        {"id_par": 4, "carta_a": "Cofre violado",          "carta_b": "Chave mestra",           "narrativa": "O cofre não foi forçado; abriram com uma chave mestra copiada."},
        {"id_par": 5, "carta_a": "Vidro quebrado",         "carta_b": "Cabine trancada",        "narrativa": "O assassino escapou pela janela da cabine após o roubo."},
        {"id_par": 6, "carta_a": "Passagem falsa",         "carta_b": "Fuga planejada",         "narrativa": "Uma das passagens recolhidas tinha um nome falso usado pelo ladrão."},
    ]
}

FASES = [FASE_1, FASE_2]


def obter_fase(numero):
    if 0 <= numero < len(FASES):
        return FASES[numero]
    raise IndexError(f"Fase {numero} não existe. Total: {len(FASES)}")
