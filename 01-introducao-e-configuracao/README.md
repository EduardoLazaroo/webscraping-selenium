# Módulo 01: Introdução ao Web Scraping e Primeiro Script no Google Colab

Neste módulo inicial, você aprenderá o que é Web Scraping, entenderá as diferenças conceituais entre Scraping e Crawling, os princípios éticos da coleta de dados e executará seu primeiro script automatizado utilizando o **Selenium 4 no Google Colab**.

---

## 🎯 1. O que é Web Scraping?

**Web Scraping** (raspagem de dados da web) é a técnica automatizada de extrair informações estruturadas de páginas da internet. Em vez de navegar manualmente e copiar dados para planilhas, escrevemos um programa em Python para acessar o site, interagir com elementos visuais, ler o conteúdo desejado e salvar tudo estruturadamente.

### 💬 Scraping vs Crawling: Qual a diferença?
- **Web Crawling**: Processo de navegar sistematicamente e de forma ampla pela web descobrindo novos links e indexando páginas (exemplo: robôs de indexação do Google e Bing).
- **Web Scraping**: Processo focado na extração de dados específicos de páginas ou estruturas pré-determinadas (exemplo: coletar título, preço e estoque de livros em um e-commerce).

---

## ⚠️ 2. Ética e Boas Práticas no Web Scraping

Antes de iniciar qualquer coleta de dados automatizada:
1. **Respeite os Termos de Serviço**: Leia as políticas e termos de uso do site alvo.
2. **Consulte o `robots.txt`**: Verifique as rotas permitidas para agentes de busca (exemplo: `https://site.com/robots.txt`).
3. **Não sobrecarregue os servidores**: Utilize tempos de espera e paginação consciente para evitar quedas no serviço.
4. **Respeite a privacidade**: Nunca colete dados sensíveis ou pessoais sem consentimento (em conformidade com a LGPD).

---

## 📦 3. Preparando o Ambiente no Google Colab

No Google Colab, não é necessário criar ambientes virtuais locais nem configurar drivers no sistema operacional. Basta executar a seguinte célula de instalação:

```bash
# ------------------------------------------------------------------------------
# INSTALAÇÃO DAS DEPENDÊNCIAS NO GOOGLE COLAB
# ------------------------------------------------------------------------------
!apt-get update
!apt-get install -y chromium-chromedriver
!pip install selenium
```

---

## 🧪 4. Seu Primeiro Script: "Hello World" no Google Colab (`01_hello_selenium.py`)

No Colab, como o navegador roda em segundo plano (Headless), configuramos o `ChromeOptions` com as opções adequadas e utilizamos `IPython.display.Image` para visualizar a página capturada.

```python
# ==============================================================================
# SCRIPT: 01_hello_selenium.py
# OBJETIVO: Verificar a inicialização do Selenium 4 no Google Colab.
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from IPython.display import Image, display

def criar_driver():
    """Configura o Chrome WebDriver com as flags obrigatórias para o Google Colab."""
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    )
    return webdriver.Chrome(options=options)

def main():
    print("🚀 Inicializando o navegador Google Chrome no Colab...")
    driver = criar_driver()
    
    try:
        url_alvo = "https://www.python.org"
        print(f"🌐 Navegando para: {url_alvo}")
        driver.get(url_alvo)
        
        # Leitura de metadados
        titulo_pagina = driver.title
        url_atual = driver.current_url
        print("✅ Página carregada com sucesso!")
        print(f"📌 Título da página: '{titulo_pagina}'")
        print(f"🔗 URL atual: '{url_atual}'")
        
        # Salva e exibe o screenshot no Colab
        nome_screenshot = "01_resultado_python_org.png"
        driver.save_screenshot(nome_screenshot)
        print(f"\n📸 Captura salva em '{nome_screenshot}'. Exibindo imagem:")
        display(Image(nome_screenshot))
        
    except Exception as erro:
        print(f"❌ Ocorreu um erro durante a execução: {erro}")
        
    finally:
        print("\n🛑 Fechando o navegador...")
        driver.quit()
        print("🎉 Execução concluída!")

if __name__ == "__main__":
    main()
```

---

## 🔍 Explicação Detalhada do Código

- **`Options()`**: Define argumentos para o Chromium rodar no ambiente virtual do Colab sem interface gráfica (`--headless=new`, `--no-sandbox`, `--disable-dev-shm-usage`).
- **`driver = webdriver.Chrome(options=options)`**: Inicializa a sessão do Chrome no servidor do Colab.
- **`driver.get("https://www.python.org")`**: Carrega a URL especificada e aguarda o evento de carregamento do DOM.
- **`driver.title` e `driver.current_url`**: Atributos que retornam o título da aba e a URL atual carregada.
- **`driver.save_screenshot()` e `display(Image(...))`**: Salva a imagem da renderização e exibe na saída da célula do Colab.
- **`driver.quit()`**: Encerra o processo do navegador e libera a memória alocada no Colab.

---

## 📌 Exercício Proposto no Colab

1. Copie o script acima para uma célula do Google Colab.
2. Altere o site alvo para `https://www.wikipedia.org`.
3. Imprima o título retornado e visualize a captura de tela gerada no próprio notebook.

---

[← Voltar ao Sumário Principal](../README.md) | [Ir para o Módulo 02 →](../02-fundamentos-navegacao/README.md)
