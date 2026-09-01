# ==============================================================================
# SCRIPT: 01_hello_selenium.py
# OBJETIVO: Verificar a instalação do Selenium 4 e abrir o navegador Chrome.
# ==============================================================================

from selenium import webdriver
import time

def main():
    print("🚀 Iniciando o navegador Google Chrome...")
    
    # Inicializa a instância do driver do Chrome.
    # Graças ao Selenium 4, o driver é baixado e configurado automaticamente!
    driver = webdriver.Chrome()
    
    try:
        # Define a URL que desejamos acessar
        url_alvo = "https://www.python.org"
        print(f"🌐 Navegando para: {url_alvo}")
        
        # O método .get() instrui o navegador a carregar a página especificada
        driver.get(url_alvo)
        
        # Obtém o título da página carregada no navegador
        titulo_pagina = driver.title
        print(f"✅ Página carregada com sucesso!")
        print(f"📌 Título da página: '{titulo_pagina}'")
        
        # Pausa temporária de 3 segundos apenas para podermos visualizar o navegador aberto
        time.sleep(3)
        
    except Exception as erro:
        print(f"❌ Ocorreu um erro durante a execução: {erro}")
        
    finally:
        # O bloco 'finally' garante que o navegador será fechado mesmo se ocorrer erro.
        print("🛑 Fechando o navegador...")
        driver.quit()
        print("🎉 Execução concluída!")

if __name__ == "__main__":
    main()
