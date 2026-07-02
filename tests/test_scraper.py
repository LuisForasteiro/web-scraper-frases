"""Testes do Web Scraper de Frases (pytest).

Nenhum teste acessa a internet: usamos HTML de exemplo e uma Session falsa.
"""
import csv
from pathlib import Path

from scraper import Frase, coletar, extrair_frases, salvar_csv

HTML_EXEMPLO = """
<html><body>
  <div class="quote">
    <span class="text">"A vida e bela"</span>
    <small class="author">Fulano</small>
    <a class="tag">vida</a><a class="tag">inspiracao</a>
  </div>
  <div class="quote">
    <span class="text">"Codar e arte"</span>
    <small class="author">Ciclano</small>
    <a class="tag">codigo</a>
  </div>
</body></html>
"""

HTML_VAZIO = "<html><body></body></html>"

# Bloco sem <small class="author"> -> deve ser ignorado.
HTML_MALFORMADO = """
<html><body>
  <div class="quote"><span class="text">"Sem autor"</span></div>
</body></html>
"""


class _FakeResposta:
    def __init__(self, texto):
        self.text = texto

    def raise_for_status(self):
        pass


class _FakeSession:
    """Devolve as paginas em sequencia; depois disso, paginas vazias."""

    def __init__(self, paginas):
        self._paginas = paginas
        self.chamadas = 0

    def get(self, url, timeout=None):
        indice = self.chamadas
        self.chamadas += 1
        html = self._paginas[indice] if indice < len(self._paginas) else HTML_VAZIO
        return _FakeResposta(html)


def test_extrair_frases_conta_certo():
    assert len(extrair_frases(HTML_EXEMPLO)) == 2


def test_extrair_frases_campos():
    frases = extrair_frases(HTML_EXEMPLO)
    assert frases[0].autor == "Fulano"
    assert frases[0].tags == "vida, inspiracao"
    assert frases[1].texto == '"Codar e arte"'


def test_extrair_frases_html_vazio():
    assert extrair_frases(HTML_VAZIO) == []


def test_extrair_frases_ignora_bloco_malformado():
    assert extrair_frases(HTML_MALFORMADO) == []


def test_coletar_para_na_pagina_vazia():
    session = _FakeSession([HTML_EXEMPLO, HTML_VAZIO])
    frases = coletar(paginas=5, session=session, pausa=0)
    assert len(frases) == 2       # so a primeira pagina tinha frases
    assert session.chamadas == 2  # parou assim que achou pagina vazia


def test_salvar_csv(tmp_path: Path):
    saida = tmp_path / "frases.csv"
    salvar_csv([Frase(texto="t", autor="a", tags="x, y")], saida)

    linhas = list(csv.DictReader(saida.open(encoding="utf-8")))
    assert linhas[0]["autor"] == "a"
    assert linhas[0]["tags"] == "x, y"
    assert linhas[0]["texto"] == "t"
