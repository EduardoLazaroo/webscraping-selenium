# Módulo 00: Configuração e Execução do Selenium no Google Colab

O **Google Colaboratory (Colab)** é uma plataforma gratuita da Google baseada em Jupyter Notebooks que roda na nuvem sobre um sistema operacional Linux (Ubuntu). 

Por ser um ambiente em nuvem **sem tela / monitor físico (Headless)**, o Selenium precisa de configurações e pacotes específicos para funcionar perfeitamente sem falhas.

---

## 🚀 1. O que você precisa saber sobre o Google Colab

1. **Modo Headless Obrigatório (`--headless=new`)**: Não há ambiente de desktop com janelas visíveis no Colab. O Chrome deve rodar em segundo plano na memória.
2. **Permissões do Linux (`--no-sandbox`)**: Como o Colab executa os processos como usuário root em containers, essa flag é obrigatória para evitar bloqueios de segurança do Chrome.
3. **Memória Compartilhada (`--disable-dev-shm-usage`)**: Por padrão, o Linux aloca uma partição pequena de memória compartilhada (`/dev/shm`). Essa flag instrui o Chrome a usar o diretório temporário `/tmp`, evitando quebras por falta de memória.
4. **Resolução Virtual (`--window-size=1920,1080`)**: Garante que os elementos da página sejam renderizados com o layout completo de desktop.

---

## 🛠️ 2. Célula 1: Instalação das Dependências no Colab

Crie a primeira célula de código no seu Notebook do Google Colab e execute:

```bash
# ------------------------------------------------------------------------------
# CÉLULA 1: INSTALAÇÃO DO CHROMIUM, CHROMEDRIVER E SELENIUM NO COLAB
# ------------------------------------------------------------------------------
# Atualiza os pacotes e instala o navegador Chromium e seu respectivo driver
!apt-get update
!apt-get install -y chromium-chromedriver

# Instala o Selenium 4
!pip install selenium
```

---

## 🐍 3. Célula 2: Função Padrão de Inicialização do Driver

Cole esta função em uma célula de código no Colab. Você poderá chamá-la sempre que precisar instanciar o navegador:

```python
# ------------------------------------------------------------------------------
# CÉLULA 2: FUNÇÃO DE CRIAÇÃO DO DRIVER NO GOOGLE COLAB
# ------------------------------------------------------------------------------
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def criar_driver_colab():
    """
    Cria e retorna uma instância do Chrome WebDriver configurada para o Google Colab.
    """
    chrome_options = Options()
    
    # Flags essenciais para o ambiente Linux sem interface gráfica do Colab
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    
    # User-Agent para simular um navegador desktop padrão
    chrome_options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    )

    driver = webdriver.Chrome(options=chrome_options)
    return driver
```

---

## 🖼️ 4. Visualizando Screenshots no Próprio Notebook do Colab

Como o navegador não abre uma janela na sua tela, a melhor forma de inspecionar visualmente o que o Selenium está enxergando é salvando um screenshot e exibindo-o na célula com a biblioteca nativa `IPython.display`:

```python
from IPython.display import Image, display

# Captura a tela da página atual
driver.save_screenshot("captura_colab.png")

# Renderiza a imagem diretamente dentro do notebook do Colab
display(Image("captura_colab.png"))
```

---

## 💾 5. Baixando Arquivos CSV / JSON Gerados no Colab

Quando seu scraper salvar arquivos `.csv` ou `.json` no disco do Colab, você pode baixá-los para o seu computador pessoal com o módulo `google.colab.files`:

```python
from google.colab import files

# Faz o download do arquivo diretamente para o seu navegador
files.download("resultado_scraping.csv")
files.download("resultado_scraping.json")
```

---

## 🧪 6. Teste Prático "Hello World" no Google Colab

Execute o bloco abaixo em uma nova célula do seu notebook para validar se tudo está funcionando perfeitamente:

```python
# ==============================================================================
# TESTE COMPLETO NO GOOGLE COLAB
# ==============================================================================
from IPython.display import Image, display

print("🚀 Inicializando driver no Google Colab...")
driver = criar_driver_colab()

try:
    url = "https://www.python.org"
    print(f"🌐 Acessando: {url}")
    driver.get(url)

    print(f"📌 Título da página: '{driver.title}'")
    print(f"🔗 URL atual: '{driver.current_url}'")

    # Salva e renderiza a captura de tela no Colab
    driver.save_screenshot("python_org_colab.png")
    print("\n📸 Captura de tela gerada com sucesso:")
    display(Image("python_org_colab.png"))

finally:
    driver.quit()
    print("\n🛑 Driver encerrado com sucesso!")
```

---

[← Voltar ao Sumário Principal](../README.md) | [Ir para o Módulo 01 →](../01-introducao-e-configuracao/README.md)
