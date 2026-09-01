# 🐍 Curso Completo de Web Scraping com Python e Selenium 4 (Compatível com Local & Google Colab)

Seja bem-vindo ao **Guia Definitivo e Didático de Web Scraping com Python e Selenium 4**! Este material foi desenvolvido para estudantes, professores e desenvolvedores que buscam um conteúdo prático, rico em comentários e **100% pronto para rodar tanto em seu computador local (Windows/Mac/Linux) quanto no Google Colab**.

---

## 🗺️ Sumário do Curso

O curso está organizado em 10 módulos em arquivos Markdown (`.md`) e scripts Python (`.py`):

0. [Módulo 00 - Executando no Google Colab (Guia Rápido)](./00-configuracao-google-colab/README.md)
   - O que muda no ambiente de nuvem sem interface gráfica (Headless).
   - Instalação das dependências no Colab (`!apt-get install chromium-chromedriver`).
   - Visualização de screenshots (`IPython.display.Image`) e download de arquivos CSV/JSON.

1. [Módulo 01 - Introdução e Configuração de Ambiente](./01-introducao-e-configuracao/README.md)
   - O que é Web Scraping vs Web Crawling e princípios éticos.
   - Instalação do Python, `venv` e Selenium 4 (Selenium Manager).
   - Primeiro script "Hello World" com Selenium.

2. [Módulo 02 - Fundamentos de Navegação Web](./02-fundamentos-navegacao/README.md)
   - Controle da janela, comandos `get()`, `back()`, `forward()`, `refresh()`.
   - Leitura de metadados (`title`, `current_url`, `page_source`) e screenshots.
   - Diferença entre `close()` e `quit()`.

3. [Módulo 03 - Localização de Elementos no DOM](./03-localizacao-de-elementos/README.md)
   - A classe `By` e `find_element` vs `find_elements`.
   - **Super Guia XPATH Relativo** (atributos, textos, `contains`, eixos) e **CSS Selectors**.

4. [Módulo 04 - Interações com Elementos e Formulários](./04-interacoes-e-formularios/README.md)
   - Cliques, digitação (`send_keys`), teclas especiais (`Keys`), campos limpos (`clear`).
   - Manipulação de Dropdowns com a classe `Select`.
   - Ações compostas e gestos de mouse com `ActionChains` (Hover, Drag and Drop).

5. [Módulo 05 - Gerenciamento de Esperas (Waits)](./05-gerenciamento-de-esperas-waits/README.md)
   - Por que páginas dinâmicas quebram scripts simples e por que NUNCA usar `time.sleep()`.
   - Esperas Implícitas vs Esperas Explícitas (`WebDriverWait` + `expected_conditions`).

6. [Módulo 06 - Janelas, iFrames e Alertas JavaScript](./06-janelas-frames-e-alertas/README.md)
   - Navegação dentro de `<iframe>` (`switch_to.frame`).
   - Múltiplas abas/janelas (`window_handles`) e resposta a Alertas JS nativos (`switch_to.alert`).

7. [Módulo 07 - Execução de JavaScript e Scroll Dinâmico](./07-execucao-javascript-e-scroll/README.md)
   - Injeção de scripts com `execute_script()`, cliques forçados e estilos CSS.
   - Técnicas de rolagem de página e algoritmo de **Scroll Infinito**.

8. [Módulo 08 - Recursos Avançados, Boas Práticas e Anti-Bot](./08-avancado-boas-praticas-anti-bot/README.md)
   - `ChromeOptions`: modo Headless, User-Agent customizado, contorno de detecção anti-bot (`navigator.webdriver`).
   - Tratamento de exceções e gravação dos dados em **CSV** e **JSON**.

9. [Módulo 09 - Projeto Prático Completo End-to-End](./09-projeto-pratico-completo/README.md)
   - Web Scraper completo de e-commerce com paginação de múltiplas páginas, extração de catálogo e exportação dupla de arquivos.

---

## ⚡ Como Rodar os Scripts no Google Colab vs Localmente

Todos os códigos Python deste repositório possuem **auto-detecção de ambiente**.

```python
import sys
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def obter_driver():
    options = Options()
    
    # Se estiver no Google Colab, aplica configurações de Nuvem Headless automaticamente!
    if 'google.colab' in sys.modules:
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
    else:
        # Se for no seu PC local, maximiza a janela gráfica normalmente
        options.add_argument("--start-maximized")

    return webdriver.Chrome(options=options)
```

- **Para rodar no Google Colab**: Basta executar a célula de instalação inicial do [Módulo 00](./00-configuracao-google-colab/README.md) e copiar qualquer script para uma célula de código.
- **Para rodar localmente**: Clone o repositório, ative o `venv`, instale `pip install selenium` e execute qualquer script `.py`.

---

Aproveite o curso e bons estudos! 🚀
