# ==============================================================================
# SCRIPT: 01_hello_selenium.py
# OBJETIVO: Verificar a instalação do Selenium 4 (Compatível com Local e Google Colab).
# ==============================================================================

import sys
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

def criar_driver():
    """Cria uma instância do Chrome WebDriver compatível com Local e Google Colab."""
    options = Options()
    if 'google.colab' in sys.modules:
        print("⚡ Executando no Google Colab! Aplicando flags headless...")
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
    else:
        print("💻 Executando em ambiente local...")
        options.add_argument("--start-maximized")

    return webdriver.Chrome(options=options)

def main():
    print("🚀 Iniciando o navegador Google Chrome...")
    driver = criar_driver()
    
    try:
        url_alvo = "https://www.python.org"
        print(f"🌐 Navegando para: {url_alvo}")
        driver.get(url_alvo)
        
        titulo_pagina = driver.title
        print(f"✅ Página carregada com sucesso!")
        print(f"📌 Título da página: '{titulo_pagina}'")
        
        time.sleep(3)
        
    except Exception as erro:
        print(f"❌ Ocorreu um erro durante a execução: {erro}")
        
    finally:
        print("🛑 Fechando o navegador...")
        driver.quit()
        print("🎉 Execução concluída!")

if __name__ == "__main__":
    main()
