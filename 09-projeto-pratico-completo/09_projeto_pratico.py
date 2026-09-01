# ==============================================================================
# SCRIPT: 09_projeto_pratico.py
# PROJETO FINAL: Web Scraper de E-Commerce com Paginação no Google Colab
# SITE ALVO: http://books.toscrape.com/
# AMBIENTE: Google Colaboratory (Linux Headless)
# ==============================================================================

import csv
import json
import time
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException


def iniciar_driver() -> webdriver.Chrome:
    """
    Configura e inicializa o navegador Chrome otimizado para o Google Colab.
    """
    print("🛠️ Configurando opções do navegador para o Google Colab...")
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    
    # Evasão de detecção
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    )

    driver = webdriver.Chrome(options=options)
    
    # Mascara a flag navigator.webdriver
    driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
        "source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
    })
    
    return driver


def extrair_livros_da_pagina(driver: webdriver.Chrome) -> list:
    """
    Extrai as informações de todos os livros presentes na página atual.
    """
    livros_pagina = []
    artigos = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")

    for artigo in artigos:
        try:
            # 1. Título e link de detalhes
            elem_link = artigo.find_element(By.CSS_SELECTOR, "h3 > a")
            titulo = elem_link.get_attribute("title")
            link_detalhes = elem_link.get_attribute("href")

            # 2. Preço
            preco = artigo.find_element(By.CLASS_NAME, "price_color").text

            # 3. Disponibilidade no estoque
            estoque = artigo.find_element(By.XPATH, ".//p[contains(@class, 'instock')]").text.strip()

            # 4. Avaliação por estrelas
            elem_star = artigo.find_element(By.CSS_SELECTOR, "p.star-rating")
            classes = elem_star.get_attribute("class").split()
            nota = [c for c in classes if c != "star-rating"][0]

            livros_pagina.append({
                "titulo": titulo,
                "preco": preco,
                "estoque": estoque,
                "avaliacao": nota,
                "link_detalhes": link_detalhes,
                "data_coleta": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })

        except NoSuchElementException as err_item:
            print(f"⚠️ Campo ausente em um dos itens: {err_item}")
            continue

    return livros_pagina


def salvar_dados_json(dados: list, arquivo_saida: str):
    """
    Salva a lista de dicionários em um arquivo formato JSON.
    """
    with open(arquivo_saida, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)
    print(f"💾 Arquivo JSON salvo com sucesso: '{arquivo_saida}' ({len(dados)} itens)")


def salvar_dados_csv(dados: list, arquivo_saida: str):
    """
    Salva a lista de dicionários em um arquivo formato CSV.
    """
    if not dados:
        print("⚠️ Nenhum dado para salvar em CSV.")
        return

    colunas = dados[0].keys()
    with open(arquivo_saida, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=colunas)
        writer.writeheader()
        writer.writerows(dados)
    print(f"💾 Arquivo CSV salvo com sucesso: '{arquivo_saida}' ({len(dados)} itens)")


def executar_scraper(max_paginas: int = 3):
    """
    Função principal que orquestra a navegação, paginação e salvamento de dados no Google Colab.
    """
    inicio_execucao = time.time()
    url_inicial = "http://books.toscrape.com/"
    
    driver = iniciar_driver()
    wait = WebDriverWait(driver, 10)
    
    todos_os_livros = []
    pagina_atual = 1

    try:
        print(f"\n🌐 Conectando a: {url_inicial}")
        driver.get(url_inicial)

        while pagina_atual <= max_paginas:
            print(f"\n📄 --- RASPANDO PÁGINA {pagina_atual} de {max_paginas} ---")
            
            # Aguarda o catálogo estar presente no DOM
            wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "article.product_pod")))
            
            # Coleta os livros da página
            livros_coletados = extrair_livros_da_pagina(driver)
            todos_os_livros.extend(livros_coletados)
            print(f"✅ {len(livros_coletados)} livros coletados na página {pagina_atual}.")

            # Paginação com botão Next
            try:
                botao_proximo = driver.find_element(By.XPATH, "//li[@class='next']/a")
                print("➡️ Botão 'Next' encontrado. Navegando para a próxima página...")
                botao_proximo.click()
                pagina_atual += 1
            except NoSuchElementException:
                print("🏁 Fim do catálogo alcançado (sem botão Next).")
                break

    except Exception as erro_geral:
        print(f"❌ Ocorreu um erro crítico durante a raspagem: {erro_geral}")

    finally:
        print("\n🛑 Encerrando sessão do Selenium WebDriver no Colab...")
        driver.quit()

    # Relatório final
    tempo_total = round(time.time() - inicio_execucao, 2)
    print("\n" + "=" * 50)
    print("📊 RELATÓRIO FINAL DA EXECUÇÃO NO GOOGLE COLAB")
    print(f"  • Total de livros raspados: {len(todos_os_livros)}")
    print(f"  • Páginas percorridas: {pagina_atual - 1 if pagina_atual > max_paginas else pagina_atual}")
    print(f"  • Tempo total gasto: {tempo_total} segundos")
    print("=" * 50 + "\n")

    # Salva os arquivos no disco
    nome_json = "relatorio_livros_final.json"
    nome_csv = "relatorio_livros_final.csv"
    salvar_dados_json(todos_os_livros, nome_json)
    salvar_dados_csv(todos_os_livros, nome_csv)

    # Download direto no Colab
    try:
        from google.colab import files
        print("\n📥 Fazendo o download dos relatórios gerados:")
        files.download(nome_csv)
        files.download(nome_json)
    except ImportError:
        pass

    print("\n🎉 PARABÉNS! Você concluiu com sucesso o projeto prático de Web Scraping no Google Colab!")


if __name__ == "__main__":
    executar_scraper(max_paginas=3)
