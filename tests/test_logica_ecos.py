from src.dados import formatar_tempo
from src.fases import obter_fase


def test_formatar_tempo_minutos_e_segundos():
    """Deve converter 90 segundos em '01:30'."""
    assert formatar_tempo(90) == "01:30"


def test_formatar_tempo_zero():
    """Deve retornar '00:00' para zero segundos."""
    assert formatar_tempo(0) == "00:00"


def test_formatar_tempo_apenas_segundos():
    """Deve converter 45 segundos em '00:45'."""
    assert formatar_tempo(45) == "00:45"


def test_obter_fase_retorna_fase_correta():
    """Deve retornar a fase 1 ao solicitar indice 0."""
    fase = obter_fase(0)
    assert fase["nome"] == "Caso 01 — A Mansão Blackwood"


def test_fase_tem_oito_pares():
    """A fase 1 deve ter exatamente 8 pares de cartas."""
    fase = obter_fase(0)
    assert len(fase["pares"]) == 8


def test_pares_tem_campos_obrigatorios():
    """Cada par deve ter os campos id_par, carta_a, carta_b e narrativa."""
    fase = obter_fase(0)
    for par in fase["pares"]:
        assert "id_par"    in par
        assert "carta_a"   in par
        assert "carta_b"   in par
        assert "narrativa" in par


def test_ids_de_pares_sao_unicos():
    """Cada par deve ter um id_par unico dentro da fase."""
    fase = obter_fase(0)
    ids = [par["id_par"] for par in fase["pares"]]
    assert len(ids) == len(set(ids))


def test_narrativa_nao_vazia():
    """Nenhum par deve ter narrativa vazia."""
    fase = obter_fase(0)
    for par in fase["pares"]:
        assert par["narrativa"].strip() != ""