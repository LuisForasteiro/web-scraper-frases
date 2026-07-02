# 🕷️ Web Scraper de Frases

![Python](https://img.shields.io/badge/Python-3.8+-00bfbf?style=for-the-badge&logo=python&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-scraping-00bfbf?style=for-the-badge)
![Tests](https://img.shields.io/badge/tests-pytest-00bfbf?style=for-the-badge&logo=pytest&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-00bfbf?style=for-the-badge)

Robô de **web scraping** em Python que percorre o site
[quotes.toscrape.com](https://quotes.toscrape.com) — um site criado
justamente para praticar scraping — coleta as **frases**, seus **autores**
e as **tags**, e salva tudo num arquivo **CSV** prontinho para abrir no Excel.

Usa `requests` para baixar as páginas e `BeautifulSoup` para ler o HTML.

## ✨ O que ele faz

- 🌐 Navega por várias páginas automaticamente (e para sozinho no fim).
- 📝 Extrai frase + autor + tags de cada citação.
- 📊 Exporta o resultado para CSV (`texto, autor, tags`).

## 🚀 Como usar

```bash
pip install -r requirements.txt

# Coleta 3 páginas (padrão) e salva em frases.csv
python scraper.py

# Coleta 5 páginas em um arquivo específico
python scraper.py --paginas 5 --saida minhas_frases.csv
```

### Exemplo de saída

```
30 frase(s) coletada(s) e salva(s) em frases.csv
```

E o `frases.csv` fica assim:

```csv
texto,autor,tags
"The world as we have created it is a process of our thinking.",Albert Einstein,"change, deep-thoughts, thinking, world"
"It is our choices, Harry...",J.K. Rowling,"abilities, choices"
```

## 🧪 Testes

Os testes **não acessam a internet** — usam um HTML de exemplo fixo, então
rodam rápido e de forma confiável.

```bash
pip install -r requirements-dev.txt
pytest
```

## 🧠 Como funciona (bem por cima)

1. `baixar_pagina()` → baixa o HTML de uma página com `requests`.
2. `extrair_frases()` → lê o HTML com `BeautifulSoup` e monta objetos `Frase`.
3. `coletar()` → repete isso por N páginas.
4. `salvar_csv()` → grava tudo no arquivo final.

Separar essas etapas deixa o código fácil de **testar** (dá pra testar a
extração sem baixar nada da web).

## 📂 Estrutura

```
web-scraper-frases/
├── scraper.py            # robô principal
├── tests/
│   └── test_scraper.py   # testes com pytest (HTML fixo)
├── pytest.ini
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## ⚖️ Uso responsável

Este projeto usa o `quotes.toscrape.com`, que **existe para ser raspado**.
Ao adaptar para outros sites, sempre respeite o `robots.txt` e os termos de
uso, e evite sobrecarregar o servidor.

## 📜 Licença

MIT — sinta-se livre para usar e modificar.

---

Feito por **[Luis Felipe](https://github.com/LuisForasteiro)** 🐍
