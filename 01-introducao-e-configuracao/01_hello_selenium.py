# ==============================================================================
# SCRIPT: 01_hello_selenium.py
# OBJETIVO: Verificar a instalação do Selenium 4 e abrir página no Google Colab.
# AMBIENTE: Google Colaboratory (Linux Headless)
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# Importação para visualização inline de imagens no Google Colab
try:
    from IPython.display import Image, display
except ImportError:
    Image, display = None, None


def criar_driver() -> webdriver.Chrome:
    """
    Cria e retorna uma instância do Chrome WebDriver configurada para o Google Colab.
    """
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
    print("🚀 Inicializando o navegador Google Chrome no Google Colab...")
    driver = criar_driver()
    
    try:
        url_alvo = "https://www.python.org"
        print(f"🌐 Navegando para: {url_alvo}")
        driver.get(url_alvo)
        
        titulo_pagina = driver.title
        url_atual = driver.current_url
        print("✅ Página carregada com sucesso!")
        print(f"📌 Título da página: '{titulo_pagina}'")
        print(f"🔗 URL atual: '{url_atual}'")
        
        # Salva a captura de tela no disco do Colab
        nome_screenshot = "01_resultado_python_org.png"
        driver.save_screenshot(nome_screenshot)
        print(f"\n📸 Captura salva como '{nome_screenshot}'.")
        
        # Se estiver em ambiente Jupyter/Colab, exibe a imagem na célula
        if display and Image:
            print("🖼️ Exibindo imagem renderizada no notebook:")
            display(Image(nome_screenshot))
        
    except Exception as erro:
        print(f"❌ Ocorreu um erro durante a execução: {erro}")
        
    finally:
        print("\n🛑 Fechando o navegador e liberando recursos...")
        driver.quit()
        print("🎉 Execução concluída!")


if __name__ == "__main__":
    main()
