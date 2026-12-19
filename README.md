# Web Scraping com Python e Selenium 4

Material didático em 10 módulos, do primeiro script ao projeto completo, com explicações em `README.md` e scripts Python prontos para rodar no Google Colab ou localmente.

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Selenium](https://img.shields.io/badge/Selenium-4-43B02A?logo=selenium&logoColor=white)](https://www.selenium.dev/)
[![Colab](https://img.shields.io/badge/Google_Colab-compatível-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/)
[![License](https://img.shields.io/badge/Licença-MIT-green)](LICENSE)

> Contexto: material de ensino de automação web e coleta de dados, preparado em setembro de 2026.

## Sobre

O curso parte da configuração do navegador headless e avança por navegação, localização de elementos (XPath e CSS), formulários, esperas explícitas, iframes, janelas e alertas, execução de JavaScript e scroll infinito, até boas práticas e exportação em CSV/JSON. O último módulo junta tudo em um scraper com paginação.

Os exemplos usam sites feitos para praticar scraping (`books.toscrape.com`, `quotes.toscrape.com` e `the-internet.herokuapp.com`), além de `python.org` no primeiro script, o que permite rodar tudo sem violar termos de uso de sites reais.

## Tecnologias

| Camada | Tecnologia |
|---|---|
| Linguagem | Python 3 |
| Automação | Selenium 4 (Chrome/Chromium headless) |
| Ambiente | Google Colab ou máquina local |
| Saídas | CSV, JSON e capturas de tela |

## Demonstração

Captura gerada pelo script do Módulo 01 (`01_hello_selenium.py`) em execução local:

![Captura gerada pelo script 01](docs/screenshots/01-resultado-hello-selenium.png)

Trecho do CSV gerado pelo projeto prático (Módulo 09), com 3 páginas e 60 livros coletados em cerca de 4 segundos:

```csv
titulo,preco,estoque,avaliacao,link_detalhes,data_coleta
A Light in the Attic,£51.77,In stock,Three,https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html,2026-12-19 11:06:29
Tipping the Velvet,£53.74,In stock,One,https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html,2026-12-19 11:06:30
```

## Execução local

Os scripts também rodam fora do Colab: o Selenium 4 baixa o driver compatível automaticamente (Selenium Manager), bastando ter o Google Chrome instalado.

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install selenium
python 09-projeto-pratico-completo/09_projeto_pratico.py
```

Os arquivos gerados (PNG, CSV e JSON) são salvos na pasta de onde o script foi executado e ficam fora do Git.

---

## Curso no Google Colab

O material foi pensado para rodar no **Google Colaboratory (Colab)**, sem instalar nada na máquina local.

---

### Instalação inicial no Google Colab (execute primeiro em qualquer notebook)

Antes de rodar qualquer script deste curso no Google Colab, crie uma célula de código inicial e execute a instalação das dependências do Linux e do Python:

```bash
# Atualiza os pacotes e instala o Chromium + ChromeDriver no ambiente Linux do Colab
!apt-get update
!apt-get install -y chromium-chromedriver

# Instala a versão mais recente do Selenium 4
!pip install selenium
```

---

### Função padrão de inicialização do driver

Todos os scripts deste curso utilizam a configuração otimizada de navegador para o ambiente em nuvem do Colab:

```python
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def criar_driver():
    """Cria e retorna uma instância do Chrome WebDriver configurada para o Google Colab."""
    options = Options()
    
    # Flags essenciais para execução sem erros no Google Colab (Linux Headless)
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    
    # User-Agent para evitar bloqueios
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    )
    
    return webdriver.Chrome(options=options)
```

---

## Sumário do curso

O curso está organizado em 10 módulos com explicações teóricas (`README.md`) e scripts Python prontos para copiar e rodar em células do Colab (`.py`):

0. [Módulo 00 - Configuração e Execução no Google Colab](./00-configuracao-google-colab/README.md)
   - Particularidades do ambiente Linux em nuvem (Headless, Sandboxing, Shm).
   - Visualização de capturas de tela inline (`IPython.display.Image`).
   - Download de arquivos gerados (`google.colab.files`).

1. [Módulo 01 - Introdução e Primeiro Script no Colab](./01-introducao-e-configuracao/README.md)
   - O que é Web Scraping vs Web Crawling e princípios éticos.
   - Instalação no Colab e primeiro script "Hello World".

2. [Módulo 02 - Fundamentos de Navegação Web](./02-fundamentos-navegacao/README.md)
   - Comandos de navegação: `get()`, `back()`, `forward()`, `refresh()`.
   - Leitura de metadados: `title`, `current_url`, `page_source`.
   - Dimensionamento de tela virtual e screenshots no Colab.

3. [Módulo 03 - Localização de Elementos no DOM](./03-localizacao-de-elementos/README.md)
   - A classe `By` e `find_element` vs `find_elements`.
   - **Guia Completo de XPATH Relativo** (atributos, textos, `contains`, eixos) e **CSS Selectors**.

4. [Módulo 04 - Interações com Elementos e Formulários](./04-interacoes-e-formularios/README.md)
   - Digitação (`send_keys`), teclas especiais (`Keys`), limpeza (`clear`) e cliques (`click`).
   - Manipulação de Dropdowns com a classe `Select`.
   - Ações compostas e gestos de mouse com `ActionChains` (Hover, Drag and Drop).

5. [Módulo 05 - Gerenciamento de Esperas (Waits)](./05-gerenciamento-de-esperas-waits/README.md)
   - Por que páginas dinâmicas (AJAX/React) quebram scripts e por que evitar `time.sleep()`.
   - Esperas Implícitas vs Esperas Explícitas (`WebDriverWait` + `expected_conditions`).

6. [Módulo 06 - Janelas, iFrames e Alertas JavaScript](./06-janelas-frames-e-alertas/README.md)
   - Navegação dentro de `<iframe>` (`switch_to.frame`).
   - Controle de múltiplas abas (`window_handles`) e alertas JS (`switch_to.alert`).

7. [Módulo 07 - Execução de JavaScript e Scroll Dinâmico](./07-execucao-javascript-e-scroll/README.md)
   - Injeção de scripts com `execute_script()`, cliques forçados e estilização.
   - Técnicas de rolagem de página e algoritmo de **Scroll Infinito**.

8. [Módulo 08 - Recursos Avançados, Boas Práticas e Anti-Bot](./08-avancado-boas-praticas-anti-bot/README.md)
   - `ChromeOptions` para evasão anti-bot (`navigator.webdriver`).
   - Tratamento de exceções resiliente e gravação em **CSV** e **JSON**.

9. [Módulo 09 - Projeto Prático Completo End-to-End](./09-projeto-pratico-completo/README.md)
   - Web Scraper completo de e-commerce com paginação de múltiplos catálogos, extração de dados e exportação de relatórios.

---

## Autor

**Eduardo Lázaro** — [GitHub](https://github.com/EduardoLazaroo) · [LinkedIn](https://www.linkedin.com/in/eduardo-lazaroo/)

## Licença

Distribuído sob a licença MIT. Veja [LICENSE](LICENSE).
