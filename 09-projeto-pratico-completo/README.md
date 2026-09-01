# Módulo 09: Projeto Prático Completo - Web Scraper de E-Commerce com Paginação no Google Colab

Chegamos ao **Projeto Prático Final**! Neste módulo, vamos consolidar todo o conhecimento adquirido ao longo do curso em um **Web Scraper Completo e Profissional**, executado diretamente no **Google Colab**.

Construiremos um scraper modular que navega pela loja virtual fictícia ([Books to Scrape](http://books.toscrape.com/)), realiza paginação automática (percorrendo múltiplas páginas de catálogo), extrai informações detalhadas dos produtos com tratamento resiliente de erros e exporta todo o dataset em arquivos **CSV** e **JSON** no Google Colab.

---

## 🎯 Requisitos e Funcionalidades do Projeto

1. **Configuração para o Google Colab**: Inicialização do Chromium com flags Headless, sem interface gráfica e evasão de detecção.
2. **Paginação Automática**: Identificar dinamicamente o botão "Next" (Próxima Página) e navegar sequencialmente pelas páginas.
3. **Extração Completa de Dados**:
   - Título do livro.
   - Preço (com moeda).
   - Avaliação por estrelas.
   - Status de disponibilidade no estoque.
   - Link direto para a página de detalhes.
   - Data e hora da coleta (`timestamp`).
4. **Gerenciamento de Esperas**: Aplicação de `WebDriverWait` para garantir estabilidade contra variações de rede.
5. **Tratamento de Exceções**: Resiliência contra campos ausentes ou timeouts.
6. **Exportação Dupla**: Salvamento dos dados em `.json` e `.csv` codificados em UTF-8 com suporte ao download no Colab.

---

## 🧱 Arquitetura das Funções

- `iniciar_driver()`: Configura e instancia o Selenium WebDriver no ambiente do Colab.
- `extrair_livros_da_pagina(driver)`: Coleta a lista de livros visíveis na página atual do catálogo.
- `salvar_dados_json(dados, arquivo)`: Exporta a lista para formato JSON.
- `salvar_dados_csv(dados, arquivo)`: Exporta a lista para formato CSV.
- `executar_scraper(max_paginas)`: Orquestra a paginação, a extração e a persistência dos relatórios.

---

## 🧪 Código Completo do Projeto Final no Google Colab (`09_projeto_pratico.py`)

```python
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

            # 4. Avaliação por estrelas (One, Two, Three, Four, Five)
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
            
            # Aguarda a renderização dos produtos
            wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "article.product_pod")))
            
            # Coleta os livros da página atual
            livros_coletados = extrair_livros_da_pagina(driver)
            todos_os_livros.extend(livros_coletados)
            print(f"✅ {len(livros_coletados)} livros coletados na página {pagina_atual}.")

            # Paginação: tenta encontrar e clicar no botão 'Next'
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

    # Salva os arquivos no disco do Colab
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
```

---

## 🏆 Conclusão do Curso

Parabéns por concluir todo o treinamento! Agora você domina:
- A configuração e execução do **Selenium 4 no Google Colab**.
- A localização precisa de elementos usando **XPATH** e **CSS Selectors**.
- O gerenciamento robusto de páginas assíncronas com **Esperas Explícitas (`WebDriverWait`)**.
- A navegação em **iFrames**, **múltiplas abas** e **alertas**.
- A injeção de **JavaScript** e algoritmos de **Scroll Infinito**.
- A evasão de assinaturas de automação e **exportação de dados em CSV e JSON**.

---

[← Módulo Anterior](../08-avancado-boas-praticas-anti-bot/README.md) | [Voltar ao Sumário Principal](../README.md)
