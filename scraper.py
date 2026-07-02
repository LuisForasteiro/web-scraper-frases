"""Web Scraper de Frases.

Robo simples de web scraping que coleta frases, autores e tags do
site https://quotes.toscrape.com (um site feito justamente para
praticar scraping) e salva tudo em um arquivo CSV.

Uso:
    python scraper.py
    python scraper.py --paginas 5 --saida frases.csv
"""
from __future__ import annotations

import argparse
import csv
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com/page/{}/"
PAUSA_PADRAO = 0.2  # segundos de espera entre paginas (educacao com o servidor)


@dataclass
class Frase:
    """Representa uma frase coletada."""

    texto: str
    autor: str
    tags: str


def extrair_frases(html: str) -> list[Frase]:
    """Extrai todas as frases de uma pagina HTML.

    Blocos malformados (sem texto ou sem autor) sao ignorados em vez de
    quebrar a coleta inteira.
    """
    soup = BeautifulSoup(html, "html.parser")
    frases: list[Frase] = []
    for bloco in soup.select("div.quote"):
        texto_el = bloco.select_one("span.text")
        autor_el = bloco.select_one("small.author")
        if texto_el is None or autor_el is None:
            continue

        tags = ", ".join(tag.get_text(strip=True) for tag in bloco.select("a.tag"))
        frases.append(
            Frase(
                texto=texto_el.get_text(strip=True),
                autor=autor_el.get_text(strip=True),
                tags=tags,
            )
        )
    return frases


def baixar_pagina(numero: int, session: requests.Session | None = None) -> str:
    """Baixa o HTML de uma pagina do site."""
    http = session or requests
    resposta = http.get(BASE_URL.format(numero), timeout=10)
    resposta.raise_for_status()
    return resposta.text


def coletar(
    paginas: int,
    session: requests.Session | None = None,
    pausa: float = PAUSA_PADRAO,
) -> list[Frase]:
    """Coleta frases de varias paginas, parando quando nao houver mais.

    Reutiliza uma unica Session (keep-alive) para todas as requisicoes.
    """
    http = session or requests.Session()
    todas: list[Frase] = []
    for numero in range(1, paginas + 1):
        frases = extrair_frases(baixar_pagina(numero, session=http))
        if not frases:
            break  # chegou ao fim das paginas
        todas.extend(frases)
        if pausa > 0 and numero < paginas:
            time.sleep(pausa)
    return todas


def salvar_csv(frases: list[Frase], caminho: Path) -> None:
    """Salva a lista de frases em um arquivo CSV."""
    with caminho.open("w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=["texto", "autor", "tags"])
        escritor.writeheader()
        for frase in frases:
            escritor.writerow(asdict(frase))


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Coleta frases de quotes.toscrape.com e salva em CSV."
    )
    parser.add_argument(
        "--paginas", type=int, default=3,
        help="Quantidade de paginas a coletar (padrao: 3)",
    )
    parser.add_argument(
        "--saida", type=Path, default=Path("frases.csv"),
        help="Arquivo CSV de saida (padrao: frases.csv)",
    )
    args = parser.parse_args(argv)

    try:
        frases = coletar(args.paginas)
    except requests.exceptions.RequestException as erro:
        print(f"Erro ao acessar o site: {erro}")
        raise SystemExit(1) from erro

    salvar_csv(frases, args.saida)
    print(f"{len(frases)} frase(s) coletada(s) e salva(s) em {args.saida}")


if __name__ == "__main__":
    main()
