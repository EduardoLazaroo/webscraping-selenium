# Módulo 09: Projeto Prático Completo - Web Scraper de E-Commerce com Paginação

Chegamos ao **Módulo Final do Curso**! Neste capítulo, vamos consolidar todo o conhecimento adquirido ao longo dos módulos anteriores em um **Projeto Prático Completo de Nível Profissional**.

Construiremos um Web Scraper modular que navega por uma loja virtual fictícia ([Books to Scrape](http://books.toscrape.com/)), realiza paginação automática (percorrendo múltiplas páginas de catálogo), extrai dados detalhados dos produtos, trata eventuais erros de forma resiliente e salva todo o dataset em arquivos **CSV** e **JSON**.

---

## 🎯 Requisitos e Funcionalidades do Projeto

1. **Configuração Profissional do Driver**: Uso de `ChromeOptions` com suporte ao modo Headless e mascaramento de automação.
2. **Paginação Automática**: Identificar dinamicamente o botão "Next" (Próxima Página) e navegar continuamente até a última página do catálogo.
3. **Extração Robusta de Dados**:
   - Título do livro.
   - Preço (com moeda).
   - Avaliação por estrelas.
   - Status de disponibilidade em estoque.
   - URL com o link direto dos detalhes do livro.
4. **Gerenciamento de Esperas**: Aplicação de `WebDriverWait` para garantir estabilidade.
5. **Tratamento de Exceções**: Resiliência contra páginas lentas ou itens com campos ausentes.
6. **Armazenamento Estruturado**: Exportação dupla para os formatos `.json` e `.csv` codificados em UTF-8.

---

## 🧱 Arquitetura do Código

Para manter o código didático e profissional, o script é organizado em funções com responsabilidades únicas:

- `iniciar_driver()`: Configura e instancia o objeto do Selenium WebDriver.
- `extrair_livros_da_pagina(driver)`: Coleta a lista de livros visíveis na página atual.
- `salvar_resultados(dados, formato)`: Exporta a lista de dicionários para disco.
- `executar_scraper()`: Função orquestradora do fluxo principal.

---

## 🧪 Código Completo do Projeto (`09_projeto_pratico.py`)

Crie o arquivo `09_projeto_pratico.py` no seu repositório:

```python
# ==============================================================================
# SCRIPT: 09_projeto_pratico.py
# PROJETO FINAL: Web Scraper de E-Commerce com Paginação e Exportação Dupla
# SITE ALVO: http://books.toscrape.com/
# AUTOR: Curso Completo de Selenium & Python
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
from selenium.common.exceptions import NoSuchElementException, TimeoutException


def iniciar_driver(headless: bool = True) -> webdriver.Chrome:
    """
    Configura e inicializa o navegador Google Chrome com opções otimizadas.
    """
    print("🛠️ Configurando opções do navegador Chrome...")
    options = Options()
    
    if headless:
        print("🕶️ Executando em MODO HEADLESS (sem interface gráfica).")
        options.add_argument("--headless=new")
    
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    )

    driver = webdriver.Chrome(options=options)
    
    # Ocultar navigator.webdriver
    driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
        "source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
    })
    
    return driver


def extrair_livros_da_pagina(driver: webdriver.Chrome) -> list:
    """
    Extrai as informações de todos os livros presentes na página atual.
    """
    livros_pagina = []
    # Localiza todos os cartões de produtos
    artigos = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")

    for artigo in artigos:
        try:
            # 1. Título do livro
            elem_link = artigo.find_element(By.CSS_SELECTOR, "h3 > a")
            titulo = elem_link.get_attribute("title")
            link_detalhes = elem_link.get_attribute("href")

            # 2. Preço
            preco = artigo.find_element(By.CLASS_NAME, "price_color").text

            # 3. Disponibilidade no estoque
            estoque = artigo.find_element(By.XPATH, ".//p[contains(@class, 'instock')]").text.strip()

            # 4. Avaliação (Estrelas)
            elem_star = artigo.find_element(By.CSS_SELECTOR, "p.star-rating")
            classes = elem_star.get_attribute("class").split()
            # As notas vêm como palavras em inglês (One, Two, Three, Four, Five)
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
    Função principal que orquestra a navegação, paginação e salvamento de dados.
    
    :param max_paginas: Número máximo de páginas a raspar para demonstração.
    """
    inicio_execucao = time.time()
    url_inicial = "http://books.toscrape.com/"
    
    # Inicializa o navegador (Defina headless=False para ver a execução na tela)
    driver = iniciar_driver(headless=True)
    wait = WebDriverWait(driver, 10)
    
    todos_os_livros = []
    pagina_atual = 1

    try:
        print(f"\n🌐 Conectando a: {url_inicial}")
        driver.get(url_inicial)

        while pagina_atual <= max_paginas:
            print(f"\n📄 --- RASPANDO PÁGINA {pagina_atual} de {max_paginas} ---")
            
            # Garante que a lista de produtos da página está presente
            wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "article.product_pod")))
            
            # Extrai os livros da página corrente
            livros_coletados = extrair_livros_da_pagina(driver)
            todos_os_livros.extend(livros_coletados)
            print(f"✅ {len(livros_coletados)} livros coletados na página {pagina_atual}.")

            # ------------------------------------------------------------------
            # NAVEGAÇÃO DE PAGINAÇÃO: Procurando o botão 'next'
            # ------------------------------------------------------------------
            try:
                botao_proximo = driver.find_element(By.XPATH, "//li[@class='next']/a")
                print("➡️ Botão 'Next' encontrado. Navegando para a próxima página...")
                botao_proximo.click()
                pagina_atual += 1
            except NoSuchElementException:
                print("🏁 Não há mais páginas disponíveis (Fim do catálogo).")
                break

    except Exception as erro_geral:
        print(f"❌ Ocorreu um erro crítico durante a raspagem: {erro_geral}")

    finally:
        print("\n🛑 Encerra sessão do Selenium WebDriver...")
        driver.quit()

    # --------------------------------------------------------------------------
    # RESUMO E EXPORTAÇÃO DOS DADOS
    # --------------------------------------------------------------------------
    tempo_total = round(time.time() - inicio_execucao, 2)
    print("\n" + "=" * 50)
    print(f"📊 RELATÓRIO FINAL DA EXECUÇÃO")
    print(f"  • Total de livros raspados: {len(todos_os_livros)}")
    print(f"  • Páginas percorridas: {pagina_atual - 1 if pagina_atual > max_paginas else pagina_atual}")
    print(f"  • Tempo total gasto: {tempo_total} segundos")
    print("=" * 50 + "\n")

    # Salva os arquivos finais
    salvar_dados_json(todos_os_livros, "relatorio_livros_final.json")
    salvar_dados_csv(todos_os_livros, "relatorio_livros_final.csv")
    print("\n🎉 PARABÉNS! Você concluiu com sucesso o projeto prático final de Web Scraping!")


if __name__ == "__main__":
    # Execute a função delimitando para 3 páginas por padrão
    executar_scraper(max_paginas=3)
```

---

## 🔍 Análise dos Resultados

Após executar o script `09_projeto_pratico.py`:
1. Serão gerados dois arquivos na raiz da pasta:
   - `relatorio_livros_final.json`
   - `relatorio_livros_final.csv`
2. Você pode abrir o arquivo `.csv` no Excel, Google Sheets ou no VS Code para visualizar a tabela de dados limpa e pronta para uso!

---

## 🏆 Conclusão do Curso

Parabéns por chegar ao fim desta jornada! Agora você tem em mãos uma base sólida, teórica e prática para:
- Automatizar qualquer navegador web com **Selenium 4**.
- Construir Web Scrapers resilientes com **Esperas Explícitas**.
- Contornar limitações de layouts modernos com **JavaScript** e **iFrames**.
- Raspar em alta performance com o modo **Headless**.
- Estruturar e entregar conjuntos de dados prontos para análise!

---

[← Módulo Anterior](../08-avancado-boas-praticas-anti-bot/README.md) | [Voltar ao Sumário Principal](../README.md)
