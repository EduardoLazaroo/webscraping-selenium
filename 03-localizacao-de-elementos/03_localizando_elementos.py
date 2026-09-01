# ==============================================================================
# SCRIPT: 03_localizando_elementos.py
# OBJETIVO: Demonstrar todas as formas de localizar elementos HTML no Selenium.
# SITE ALVO: http://books.toscrape.com/
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def executar_localizacao():
    print("🚀 Iniciando o navegador para o site Books to Scrape...")
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        driver.get("http://books.toscrape.com/")
        print("✅ Site carregado com sucesso!\n")

        header_h1 = driver.find_element(By.TAG_NAME, "h1")
        print(f"1. [TAG_NAME] Título H1 do site: '{header_h1.text}'")

        alerta_info = driver.find_element(By.CLASS_NAME, "alert-warning")
        print(f"2. [CLASS_NAME] Texto do aviso: '{alerta_info.text.strip()}'")

        link_travel = driver.find_element(By.LINK_TEXT, "Travel")
        print(f"3. [LINK_TEXT] Texto do Link: '{link_travel.text}' | URL: {link_travel.get_attribute('href')}")

        livros = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")
        print(f"\n4. [find_elements] Total de livros encontrados na página inicial: {len(livros)}")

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

        time.sleep(3)

    except Exception as e:
        print(f"❌ Erro ao localizar elemento: {e}")

    finally:
        driver.quit()
        print("\n🛑 Navegador fechado.")

if __name__ == "__main__":
    executar_localizacao()
