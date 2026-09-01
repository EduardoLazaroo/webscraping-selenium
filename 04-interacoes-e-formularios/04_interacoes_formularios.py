# ==============================================================================
# SCRIPT: 04_interacoes_formularios.py
# OBJETIVO: Formulários, Select e ActionChains no Google Colab.
# SITE ALVO: https://the-internet.herokuapp.com
# AMBIENTE: Google Colaboratory (Linux Headless)
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.options import Options
import time


def criar_driver() -> webdriver.Chrome:
    """Configura o Chrome WebDriver para o Google Colab."""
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


def testar_interacoes():
    print("🚀 Inicializando o navegador no Google Colab...")
    driver = criar_driver()

    try:
        # 1. Inputs e digitação
        url = "https://the-internet.herokuapp.com/inputs"
        print(f"🌐 Acessando página de inputs: {url}")
        driver.get(url)

        campo_numero = driver.find_element(By.TAG_NAME, "input")
        
        print("✍️ Digitando o número '12345'...")
        campo_numero.send_keys("12345")

        print("🧹 Limpando o campo...")
        campo_numero.clear()

        print("✍️ Digitando o número '98765'...")
        campo_numero.send_keys("98765")

        # 2. Manipulação de Dropdowns
        url_dropdown = "https://the-internet.herokuapp.com/dropdown"
        print(f"\n🌐 Acessando página de Dropdown: {url_dropdown}")
        driver.get(url_dropdown)

        elemento_select = driver.find_element(By.ID, "dropdown")
        select = Select(elemento_select)

        todas_opcoes = select.options
        print(f"📌 Total de opções no Dropdown: {len(todas_opcoes)}")
        for op in todas_opcoes:
            print(f"   -> Opção: '{op.text}' | Valor: '{op.get_attribute('value')}'")

        print("👉 Selecionando 'Option 2' pelo texto visível...")
        select.select_by_visible_text("Option 2")

        print("👉 Selecionando 'Option 1' pelo índice...")
        select.select_by_index(1)

        # 3. ActionChains e Hover
        url_hovers = "https://the-internet.herokuapp.com/hovers"
        print(f"\n🌐 Acessando página de Hovers: {url_hovers}")
        driver.get(url_hovers)

        avatar_1 = driver.find_element(By.XPATH, "(//div[@class='figure'])[1]")

        actions = ActionChains(driver)
        print("🖱️ Passando o mouse (hover) sobre a primeira imagem de perfil...")
        actions.move_to_element(avatar_1).perform()

        legenda = driver.find_element(By.XPATH, "(//div[@class='figcaption']/h5)[1]")
        print(f"✅ Texto da legenda que apareceu no hover: '{legenda.text}'")

    except Exception as e:
        print(f"❌ Erro durante as interações: {e}")

    finally:
        print("\n🛑 Fechando o navegador no Google Colab...")
        driver.quit()


if __name__ == "__main__":
    testar_interacoes()
