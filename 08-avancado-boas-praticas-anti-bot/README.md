# Módulo 08: Recursos Avançados, Evasão Anti-Bot e Exportação no Google Colab

No Google Colab, todo o processo de automação e scraping é executado em segundo plano (Headless). Muitos sites modernos implementam verificações no JavaScript para detectar e bloquear requisições automatizadas do Selenium.

Neste módulo avançado, aprenderemos a ocultar assinaturas de automação, configurar opções anti-bloqueio, tratar exceções de forma robusta e salvar os dados raspados em arquivos **CSV** e **JSON**, permitindo o download direto pelo Google Colab.

---

## 🕶️ 1. Configurações Avançadas de Evasão Anti-Bot no Colab

Por padrão, o navegador controlado pelo Selenium define a variável `navigator.webdriver = true`. Além disso, o User-Agent padrão indica uma sessão de testes.

Para contornar essa detecção no Colab:

```python
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

options = Options()

# 1. Flags essenciais para o Colab
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")

# 2. Desativar flags de automação
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)

# 3. User-Agent realista de Desktop
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
)

driver = webdriver.Chrome(options=options)

# 4. Injetar CDP para ocultar o navigator.webdriver antes do carregamento da página
driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
    "source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
})
```

---

## 🛡️ 2. Tratamento de Exceções Comuns

```python
from selenium.common.exceptions import (
    NoSuchElementException,
    TimeoutException,
    StaleElementReferenceException,
    ElementClickInterceptedException
)

try:
    elemento = driver.find_element(By.ID, "preco")
except NoSuchElementException:
    print("⚠️ Elemento não encontrado no HTML.")
except TimeoutException:
    print("⏰ Tempo limite de espera excedido.")
except StaleElementReferenceException:
    print("🔄 Elemento recarregado no DOM. É necessário relocalizar.")
```

---

## 💾 3. Salvando e Baixando Dados no Google Colab

### Exportando para JSON:
```python
import json

with open("dados.json", "w", encoding="utf-8") as f:
    json.dump(lista_dados, f, ensure_ascii=False, indent=4)
```

### Exportando para CSV:
```python
import csv

with open("dados.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["titulo", "preco", "avaliacao"])
    writer.writeheader()
    writer.writerows(lista_dados)
```

### Baixando para o seu computador no Google Colab:
```python
from google.colab import files

files.download("dados.csv")
files.download("dados.json")
```

---

## 🧪 4. Script Completo Demonstrativo no Colab (`08_avancado_anti_bot_export.py`)

```python
# ==============================================================================
# SCRIPT: 08_avancado_anti_bot_export.py
# OBJETIVO: Headless, evasão anti-bot e exportação CSV/JSON no Google Colab.
# SITE ALVO: http://books.toscrape.com/
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException
import json
import csv

def criar_driver():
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
        print(f"🌐 Acessando: {url}")
        driver.get(url)

        elementos_livros = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")
        print(f"📦 Total de itens encontrados: {len(elementos_livros)}")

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

        print(f"✅ Extração de {len(lista_produtos)} produtos concluída!")

        # 1. Exportando JSON
        nome_json = "livros_extraidos.json"
        with open(nome_json, "w", encoding="utf-8") as f_json:
            json.dump(lista_produtos, f_json, ensure_ascii=False, indent=4)
        print(f"💾 Arquivo JSON salvo: '{nome_json}'")

        # 2. Exportando CSV
        nome_csv = "livros_extraidos.csv"
        with open(nome_csv, "w", newline="", encoding="utf-8") as f_csv:
            writer = csv.DictWriter(f_csv, fieldnames=["titulo", "preco", "avaliacao"])
            writer.writeheader()
            writer.writerows(lista_produtos)
        print(f"💾 Arquivo CSV salvo: '{nome_csv}'")

        # Se estiver no Colab, é possível baixar automaticamente:
        try:
            from google.colab import files
            print("\n📥 Iniciando download automático dos arquivos gerados...")
            files.download(nome_csv)
            files.download(nome_json)
        except ImportError:
            pass

    except Exception as e:
        print(f"❌ Erro na execução principal: {e}")

    finally:
        driver.quit()
        print("\n🛑 Sessão finalizada.")

if __name__ == "__main__":
    executar_scraper_avancado()
```

---

## 📌 Exercício Proposto no Colab

1. Adicione um campo `"data_coleta"` em cada item extraído usando `datetime.now().strftime("%Y-%m-%d %H:%M:%S")`.
2. Execute o código no Google Colab e faça o download do arquivo CSV gerado para o seu computador.

---

[← Módulo Anterior](../07-execucao-javascript-e-scroll/README.md) | [Ir para o Módulo 09 →](../09-projeto-pratico-completo/README.md)
