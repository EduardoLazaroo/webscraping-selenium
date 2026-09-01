# ==============================================================================
# SCRIPT: 05_gerenciamento_esperas.py
# OBJETIVO: WebDriverWait e Expected Conditions (Compatível com Local e Colab).
# SITE ALVO: https://the-internet.herokuapp.com/dynamic_loading/1
# ==============================================================================

import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

def criar_driver():
    options = Options()
    if 'google.colab' in sys.modules:
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
    else:
        options.add_argument("--start-maximized")
    return webdriver.Chrome(options=options)

def testar_esperas_explicitas():
    print("🚀 Inicializando o navegador...")
    driver = criar_driver()

    try:
        url = "https://the-internet.herokuapp.com/dynamic_loading/1"
        print(f"🌐 Acessando site dinâmico: {url}")
        driver.get(url)

        wait = WebDriverWait(driver, 15)
        
        botao_start = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//div[@id='start']/button"))
        )
        print("🔘 Clicando no botão 'Start' para iniciar a requisição AJAX...")
        botao_start.click()

        print("⏳ Aguardando a barra de carregamento (loading spinner) sumir...")
        wait.until(
            EC.invisibility_of_element_located((By.ID, "loading"))
        )
        print("✅ Carregamento concluído!")

        print("🔍 Aguardando a mensagem oculta 'Hello World!' ficar visível...")
        texto_resultado = wait.until(
            EC.visibility_of_element_located((By.XPATH, "//div[@id='finish']/h4"))
        )

        print(f"🎉 Texto capturado com sucesso: '{texto_resultado.text}'")

    except Exception as e:
        print(f"❌ Erro de Timeout ou falha na espera: {e}")

    finally:
        print("\n🛑 Encerra o driver...")
        driver.quit()

if __name__ == "__main__":
    testar_esperas_explicitas()
