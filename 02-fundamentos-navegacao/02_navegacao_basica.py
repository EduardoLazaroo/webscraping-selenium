# ==============================================================================
# SCRIPT: 02_navegacao_basica.py
# OBJETIVO: Navegação, metadados e screenshots no Google Colab.
# AMBIENTE: Google Colaboratory (Linux Headless)
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

try:
    from IPython.display import Image, display
except ImportError:
    Image, display = None, None


def criar_driver() -> webdriver.Chrome:
    """Cria o Chrome WebDriver configurado para o Google Colab."""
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


def testar_navegacao():
    print("🚀 Inicializando o Google Chrome no Colab...")
    driver = criar_driver()

    try:
        url_1 = "https://www.wikipedia.org"
        print(f"\n🌐 Navegando para: {url_1}")
        driver.get(url_1)
        
        print(f"📌 Título 1: {driver.title}")
        print(f"🔗 URL Atual 1: {driver.current_url}")

        time.sleep(1)

        url_2 = "https://www.python.org"
        print(f"\n🌐 Navegando para: {url_2}")
        driver.get(url_2)

        print(f"📌 Título 2: {driver.title}")
        print(f"🔗 URL Atual 2: {driver.current_url}")

        time.sleep(1)

        print("\n⬅️ Simulando o botão 'Voltar' do navegador...")
        driver.back()
        print(f"📌 Título após voltar: {driver.title}")

        time.sleep(1)

        print("\n➡️ Simulando o botão 'Avançar' do navegador...")
        driver.forward()
        print(f"📌 Título após avançar: {driver.title}")

        print("\n🔄 Recarregando a página (Refresh)...")
        driver.refresh()

        print("\n📱 Redimensionando resolução para formato mobile (375x812)...")
        driver.set_window_size(375, 812)
        time.sleep(1)

        nome_screenshot = "02_captura_python_mobile.png"
        driver.save_screenshot(nome_screenshot)
        print(f"📸 Screenshot salvo como '{nome_screenshot}'.")

        if display and Image:
            print("🖼️ Exibindo imagem renderizada no notebook:")
            display(Image(nome_screenshot))

        html_puro = driver.page_source
        print(f"📄 Tamanho total do HTML capturado: {len(html_puro)} caracteres.")

    except Exception as e:
        print(f"❌ Erro ocorrido: {e}")

    finally:
        print("\n🛑 Encerrando sessão do driver no Colab...")
        driver.quit()


if __name__ == "__main__":
    testar_navegacao()
