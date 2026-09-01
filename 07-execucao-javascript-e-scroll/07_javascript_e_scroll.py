# ==============================================================================
# SCRIPT: 07_javascript_e_scroll.py
# OBJETIVO: Injeção de JS, clique forçado e Scroll Infinito no Google Colab.
# SITE ALVO: https://quotes.toscrape.com/scroll
# AMBIENTE: Google Colaboratory (Linux Headless)
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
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


def testar_javascript_e_scroll():
    print("🚀 Inicializando o navegador no Google Colab...")
    driver = criar_driver()

    try:
        url = "https://quotes.toscrape.com/scroll"
        print(f"🌐 Acessando site de Quotes com Scroll Infinito: {url}")
        driver.get(url)

        time.sleep(1)

        primeira_citacao = driver.find_element(By.CLASS_NAME, "quote")
        print("🎨 Destacando a primeira citação com borda vermelha e fundo amarelo...")
        driver.execute_script(
            "arguments[0].style.border='4px solid red';"
            "arguments[0].style.backgroundColor='yellow';",
            primeira_citacao
        )

        print("\n🔄 Iniciando raspagem com Scroll Infinito...")
        
        limite_tentativas = 5
        tentativa = 0
        altura_anterior = driver.execute_script("return document.body.scrollHeight")

        while tentativa < limite_tentativas:
            tentativa += 1
            print(f"📜 Rolando a página (Passo {tentativa}/{limite_tentativas})...")
            
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)

            nova_altura = driver.execute_script("return document.body.scrollHeight")
            quotes_carregadas = driver.find_elements(By.CLASS_NAME, "quote")
            print(f"   📊 Total de citações carregadas no DOM: {len(quotes_carregadas)}")

            if nova_altura == altura_anterior:
                print("🏁 Chegamos ao final absoluto de todas as quotes!")
                break
                
            altura_anterior = nova_altura

        all_quotes = driver.find_elements(By.CLASS_NAME, "quote")
        print(f"\n🎉 Raspagem finalizada! Total capturado: {len(all_quotes)} citações.")
        
        print("\n--- 📖 Exemplo das 3 últimas citações raspadas ---")
        for q in all_quotes[-3:]:
            texto = q.find_element(By.CLASS_NAME, "text").text
            autor = q.find_element(By.CLASS_NAME, "author").text
            print(f"💬 '{texto}' - Autor: {autor}")

    except Exception as e:
        print(f"❌ Erro ocorrido: {e}")

    finally:
        print("\n🛑 Fechando o navegador no Google Colab...")
        driver.quit()


if __name__ == "__main__":
    testar_javascript_e_scroll()
