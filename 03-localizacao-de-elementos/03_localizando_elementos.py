# ==============================================================================
# SCRIPT: 03_localizando_elementos.py
# OBJETIVO: Demonstrar By, XPATH e CSS Selectors no Google Colab.
# SITE ALVO: http://books.toscrape.com/
# AMBIENTE: Google Colaboratory (Linux Headless)
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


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


def executar_localizacao():
    print("🚀 Iniciando o navegador no Colab para o site Books to Scrape...")
    driver = criar_driver()

    try:
        driver.get("http://books.toscrape.com/")
        print("✅ Site carregado com sucesso!\n")

        # 1. TAG_NAME
        header_h1 = driver.find_element(By.TAG_NAME, "h1")
        print(f"1. [TAG_NAME] Título H1 do site: '{header_h1.text}'")

        # 2. CLASS_NAME
        alerta_info = driver.find_element(By.CLASS_NAME, "alert-warning")
        print(f"2. [CLASS_NAME] Texto do aviso: '{alerta_info.text.strip()}'")

        # 3. LINK_TEXT
        link_travel = driver.find_element(By.LINK_TEXT, "Travel")
        print(f"3. [LINK_TEXT] Texto do Link: '{link_travel.text}' | URL: {link_travel.get_attribute('href')}")

        # 4. find_elements com CSS Selector
        livros = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")
        print(f"\n4. [find_elements] Total de livros encontrados na página: {len(livros)}")

        print("\n--- 📚 Extraindo dados dos 3 primeiros livros com XPATH e CSS ---")
        for i, livro in enumerate(livros[:3], start=1):
            titulo_elem = livro.find_element(By.CSS_SELECTOR, "h3 > a")
            titulo = titulo_elem.get_attribute("title")
            
            preco_elem = livro.find_element(By.XPATH, ".//p[@class='price_color']")
            preco = preco_elem.text

            estoque_elem = livro.find_element(By.XPATH, ".//p[contains(@class, 'instock')]")
            estoque = estoque_elem.text.strip()

            print(f"Livro #{i}:")
            print(f"  📖 Título: {titulo}")
            print(f"  💰 Preço: {preco}")
            print(f"  📦 Estoque: {estoque}")
            print("-" * 40)

    except Exception as e:
        print(f"❌ Erro ao localizar elemento: {e}")

    finally:
        driver.quit()
        print("\n🛑 Navegador fechado no Google Colab.")


if __name__ == "__main__":
    executar_localizacao()
