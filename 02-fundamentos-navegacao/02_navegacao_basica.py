# ==============================================================================
# SCRIPT: 02_navegacao_basica.py
# OBJETIVO: Demonstrar navegação, redimensionamento, leitura de metadados e screenshot.
# ==============================================================================

from selenium import webdriver
import time

def testar_navegacao():
    print("🚀 Inicializando o Google Chrome...")
    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        print("🖥️ Janela maximizada.")

        url_1 = "https://www.wikipedia.org"
        print(f"\n🌐 Navegando para: {url_1}")
        driver.get(url_1)
        
        print(f"📌 Título 1: {driver.title}")
        print(f"🔗 URL Atual 1: {driver.current_url}")

        time.sleep(2)

        url_2 = "https://www.python.org"
        print(f"\n🌐 Navegando para: {url_2}")
        driver.get(url_2)

        print(f"📌 Título 2: {driver.title}")
        print(f"🔗 URL Atual 2: {driver.current_url}")

        time.sleep(2)

        print("\n⬅️ Simulando o botão 'Voltar' do navegador...")
        driver.back()
        print(f"📌 Título após voltar: {driver.title}")

        time.sleep(2)

        print("\n➡️ Simulando o botão 'Avançar' do navegador...")
        driver.forward()
        print(f"📌 Título após avançar: {driver.title}")

        print("\n🔄 Recarregando a página (Refresh)...")
        driver.refresh()

        print("\n📱 Redimensionando janela para formato mobile (375x812)...")
        driver.set_window_size(375, 812)
        time.sleep(2)

        nome_screenshot = "captura_python_org.png"
        driver.save_screenshot(nome_screenshot)
        print(f"📸 Screenshot salvo como '{nome_screenshot}' no diretório atual.")

        html_puro = driver.page_source
        print(f"📄 Tamanho total do HTML capturado: {len(html_puro)} caracteres.")

    except Exception as e:
        print(f"❌ Erro ocorrido: {e}")

    finally:
        print("\n🛑 Encerra sessão do driver...")
        driver.quit()

if __name__ == "__main__":
    testar_navegacao()
