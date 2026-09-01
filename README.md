# 🐍 Curso Completo de Web Scraping com Python e Selenium 4 no Google Colab

Seja bem-vindo ao **Guia Definitivo e Didático de Web Scraping com Python e Selenium 4 no Google Colab**! Este material foi 100% estruturado e otimizado para ser executado diretamente na nuvem, no ambiente gratuito do **Google Colaboratory (Colab)**, sem necessidade de instalar nada na sua máquina local e livre de erros de configuração.

---

## ⚡ Instalação Inicial no Google Colab (Execute 1º em qualquer Notebook)

Antes de rodar qualquer script deste curso no Google Colab, crie uma célula de código inicial e execute a instalação das dependências do Linux e do Python:

```bash
# Atualiza os pacotes e instala o Chromium + ChromeDriver no ambiente Linux do Colab
!apt-get update
!apt-get install -y chromium-chromedriver

# Instala a versão mais recente do Selenium 4
!pip install selenium
```

---

## 🚀 Função Padrão de Inicialização do Driver para o Google Colab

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

## 🗺️ Sumário do Curso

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

Aproveite o curso e bons estudos no Google Colab! 🚀
