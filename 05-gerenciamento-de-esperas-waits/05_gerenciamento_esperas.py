# ==============================================================================
# SCRIPT: 05_gerenciamento_esperas.py
# OBJETIVO: Demonstrar o uso profissional de WebDriverWait e Expected Conditions.
# SITE ALVO: https://the-internet.herokuapp.com/dynamic_loading/1
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def testar_esperas_explicitas():
    print("🚀 Inicializando o navegador...")
    driver = webdriver.Chrome()
    driver.maximize_window()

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
