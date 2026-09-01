# ==============================================================================
# SCRIPT: 08_avancado_anti_bot_export.py
# OBJETIVO: Headless, bypass de detecção e exportação CSV/JSON no Google Colab.
# SITE ALVO: http://books.toscrape.com/
# AMBIENTE: Google Colaboratory (Linux Headless)
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException
import json
import csv


def criar_driver() -> webdriver.Chrome:
    """Configura o Chrome WebDriver com opções anti-bot para o Google Colab."""
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    
    # Evasão simples de flags de automação
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    )

    driver = webdriver.Chrome(options=options)

    # Injeta script CDP para mascarar a propriedade navigator.webdriver
    driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
        "source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
    })
    return driver


def executar_scraper_avancado():
    print("🛠️ Inicializando Chrome com opções avançadas e Anti-Bot no Colab...")
    driver = criar_driver()

    lista_produtos = []

    try:
        url = "http://books.toscrape.com/"
        print(f"🌐 [Headless Mode] Acessando: {url}")
        driver.get(url)

        elementos_livros = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")
        print(f"📦 Total de itens encontrados na página: {len(elementos_livros)}")

        for item in elementos_livros:
            try:
                elem_link = item.find_element(By.CSS_SELECTOR, "h3 > a")
                titulo = elem_link.get_attribute("title")
                preco = item.find_element(By.CLASS_NAME, "price_color").text
                
                elem_star = item.find_element(By.CSS_SELECTOR, "p.star-rating")
                classes = elem_star.get_attribute("class").split()
                avaliacao = [c for c in classes if c != "star-rating"][0]

                lista_produtos.append({
                    "titulo": titulo,
                    "preco": preco,
                    "avaliacao": avaliacao
                })

            except NoSuchElementException as e_item:
                print(f"⚠️ Erro ao extrair item individual: {e_item}")

        print(f"✅ Extração de {len(lista_produtos)} produtos concluída com sucesso!")

        # Salvando em JSON
        nome_json = "livros_extraidos.json"
        with open(nome_json, "w", encoding="utf-8") as f_json:
            json.dump(lista_produtos, f_json, ensure_ascii=False, indent=4)
        print(f"💾 Dados salvos no arquivo JSON: '{nome_json}'")

        # Salvando em CSV
        nome_csv = "livros_extraidos.csv"
        with open(nome_csv, "w", newline="", encoding="utf-8") as f_csv:
            writer = csv.DictWriter(f_csv, fieldnames=["titulo", "preco", "avaliacao"])
            writer.writeheader()
            writer.writerows(lista_produtos)
        print(f"💾 Dados salvos no arquivo CSV: '{nome_csv}'")

        # Se executado no Google Colab, solicita o download automático dos arquivos
        try:
            from google.colab import files
            print("\n📥 Solicitando download dos arquivos via Colab...")
            files.download(nome_csv)
            files.download(nome_json)
        except ImportError:
            pass

    except Exception as e:
        print(f"❌ Erro na execução principal: {e}")

    finally:
        driver.quit()
        print("\n🛑 Sessão de scraping finalizada no Google Colab.")


if __name__ == "__main__":
    executar_scraper_avancado()
