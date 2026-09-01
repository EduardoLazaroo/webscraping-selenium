# Módulo 00: Executando Web Scraping com Selenium no Google Colab

O **Google Colab** é uma plataforma gratuita em nuvem baseada em Jupyter Notebooks. Por rodar em um servidor Linux sem tela (display gráfico), executar o Selenium no Colab exige algumas configurações especiais.

Neste guia, você aprenderá exatamente como preparar qualquer notebook do Google Colab para executar todos os scripts deste curso sem erros.

---

## 🚀 1. O que muda ao rodar no Google Colab?

1. **Sem Interface Gráfica (No GUI)**: O Colab roda em uma máquina virtual Linux remota. Por isso, o navegador **OBRIGATORIAMENTE** deve rodar em modo **Headless** (`--headless=new`).
2. **Permissões do Linux**: É necessário passar a flag `--no-sandbox` para evitar erros de permissão de usuário no Linux.
3. **Memória Compartilhada**: É necessário passar a flag `--disable-dev-shm-usage` para evitar travamentos devido ao limite da pasta `/dev/shm` no ambiente Linux do Colab.

---

## 🛠️ 2. Celula de Instalação (Execute 1º no Colab)

Copie e cole este bloco no início do seu Notebook do Google Colab (em uma célula de código contendo o comando `!`):

```bash
# ------------------------------------------------------------------------------
# CÉLULA 1: INSTALAÇÃO DAS DEPENDÊNCIAS NO GOOGLE COLAB
# ------------------------------------------------------------------------------
!pip install selenium

# Atualiza o gerenciador de pacotes apt do Linux
!apt-get update

# Instala o navegador Chromium e o chromedriver oficial do Linux
!apt-get install -y chromium-chromedriver
```

---

## 🐍 3. Função Padrão de Inicialização para o Colab

Copie e use esta função em qualquer célula do seu notebook para criar a instância do `driver` pronta para o Colab:

```python
# ------------------------------------------------------------------------------
# CÉLULA 2: CRIAÇÃO DO DRIVER COMPATÍVEL COM GOOGLE COLAB
# ------------------------------------------------------------------------------
import sys
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def criar_driver_colab():
    """
    Cria uma instância do Selenium Chrome WebDriver pré-configurada para o Google Colab.
    """
    chrome_options = Options()
    
    # Flags obrigatórias para ambiente de nuvem / Colab
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    
    # User agent padrão para evitar bloqueios
    chrome_options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    )

    driver = webdriver.Chrome(options=chrome_options)
    return driver
```

---

## 🖼️ 4. Visualizando Screenshots no Próprio Colab

Como o Colab não possui janela de navegador visível, você pode exibir screenshots capturados usando a biblioteca nativa `IPython.display`:

```python
from IPython.display import Image, display

# Tira o screenshot no Selenium
driver.save_screenshot("resultado_colab.png")

# Exibe a imagem salva dentro da própria célula do Google Colab!
display(Image("resultado_colab.png"))
```

---

## 💾 5. Baixando Arquivos CSV / JSON Gerados no Colab

Para baixar os arquivos gerados pelo seu scraper diretamente do Colab para o seu computador pessoal:

```python
from google.colab import files

# Baixa o arquivo CSV gerado para a sua máquina
files.download("livros_extraidos.csv")

# Baixa o arquivo JSON gerado
files.download("livros_extraidos.json")
```

---

## 🧪 6. Exemplo Completo "Hello World" Próprio para o Colab

Cole este código em uma nova célula do Colab e execute:

```python
# ==============================================================================
# EXEMPLO PRÁTICO PARA O GOOGLE COLAB
# ==============================================================================
from selenium.webdriver.common.by import By
from IPython.display import Image, display

print("🚀 Inicializando driver no Google Colab...")
driver = criar_driver_colab()

try:
    url = "https://www.python.org"
    print(f"🌐 Acessando: {url}")
    driver.get(url)

    print(f"📌 Título da página: '{driver.title}'")
    print(f"🔗 URL atual: '{driver.current_url}'")

    # Salva e exibe a imagem no Colab
    driver.save_screenshot("python_org_colab.png")
    print("\n📸 Exibindo captura de tela gerada:")
    display(Image("python_org_colab.png"))

finally:
    driver.quit()
    print("\n🛑 Driver encerrado com sucesso!")
```

---

[← Voltar ao Sumário Principal](../README.md) | [Ir para o Módulo 01 →](../01-introducao-e-configuracao/README.md)
