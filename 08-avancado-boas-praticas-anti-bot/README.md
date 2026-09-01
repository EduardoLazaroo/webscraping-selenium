# Módulo 08: Recursos Avançados, Evasão Anti-Bot e Exportação de Dados

Ao colocar scrapers em produção (em servidores Linux, contêineres Docker ou rotinas agendadas), você não deseja abrir janelas visíveis do navegador. Além disso, muitos sites utilizam mecânicas simples de detecção para bloquear bots.

Neste módulo avançado, você aprenderá a usar o modo **Headless**, ocultar assinaturas de automação do Selenium, tratar todas as principais exceções e salvar os dados raspados em arquivos **CSV** e **JSON**.

---

## 🕶️ 1. Modo Headless e Opções de Inicialização (`ChromeOptions`)

A classe `Options` permite customizar o comportamento do Google Chrome antes que ele seja aberto.

```python
from selenium.webdriver.chrome.options import Options

chrome_options = Options()

# 1. Modo Headless (Roda o navegador em segundo plano sem interface gráfica)
chrome_options.add_argument("--headless=new")  # Sintaxe atual do Selenium 4

# 2. Desativar aceleração de GPU e janelas pop-up de notificação
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--disable-notifications")

# 3. Definir resolução da janela virtual para o Headless
chrome_options.add_argument("--window-size=1920,1080")

# 4. Modo Incógnito
chrome_options.add_argument("--incognito")

# Passamos as opções ao instanciar o driver:
driver = webdriver.Chrome(options=chrome_options)
```

---

## 🥷 2. Evasão de Detecção de Automação Simples (Bypass Anti-Bot)

Por padrão, navegadores controlados pelo Selenium transmitem a propriedade `navigator.webdriver = true` ao site. Alguns servidores checam essa flag no JavaScript para bloquear o acesso.

Para mascarar o Selenium e fazê-lo se passar por um usuário comum navegando manualmente:

```python
# 1. Altera o User-Agent padrão do Selenium por um User-Agent comum de desktop
user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
chrome_options.add_argument(f"user-agent={user_agent}")

# 2. Desativa a flag de controle de automação do recurso Blink do Chrome
chrome_options.add_argument("--disable-blink-features=AutomationControlled")

# 3. Desativa mensagens da barra 'O Chrome está sendo controlado por software de teste'
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
chrome_options.add_experimental_option("useAutomationExtension", False)

driver = webdriver.Chrome(options=chrome_options)

# 4. Remove a flag navigator.webdriver via Script ao carregar a página
driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
    "source": """
        Object.defineProperty(navigator, 'webdriver', {
            get: () => undefined
        })
    """
})
```

---

## 🛡️ 3. Tratamento de Exceções Comuns no Selenium

Escrever código robusto significa antecipar falhas de rede ou alterações no layout HTML. As exceções mais frequentes são:

```python
from selenium.common.exceptions import (
    NoSuchElementException,
    TimeoutException,
    StaleElementReferenceException,
    ElementClickInterceptedException
)

try:
    elemento = driver.find_element(By.ID, "dados")
    elemento.click()
except NoSuchElementException:
    print("⚠️ O elemento não foi encontrado no HTML da página.")
except TimeoutException:
    print("⏰ O tempo limite de espera (WebDriverWait) foi excedido.")
except StaleElementReferenceException:
    print("🔄 O elemento foi modificado/recarregado no DOM enquanto o script tentava acessá-lo. Tente relocalizar o elemento.")
except ElementClickInterceptedException:
    print("🚫 Outro elemento (modal/banner) bloqueou o clique. Use um clique forçado via JS.")
```

---

## 💾 4. Salvação de Dados Raspados em CSV e JSON

Uma raspagem só é útil se os dados capturados forem estruturados e armazenados para análise posterior.

### Exportando para JSON:
```python
import json

dados = [
    {"titulo": "Livro A", "preco": "R$ 50,00"},
    {"titulo": "Livro B", "preco": "R$ 80,00"}
]

with open("produtos.json", "w", encoding="utf-8") as file:
    json.dump(dados, file, ensure_ascii=False, indent=4)
```

### Exportando para CSV (com a biblioteca padrão `csv`):
```python
import csv

dados = [
    {"titulo": "Livro A", "preco": "R$ 50,00"},
    {"titulo": "Livro B", "preco": "R$ 80,00"}
]

with open("produtos.csv", "w", newline="", encoding="utf-8") as file:
    colunas = ["titulo", "preco"]
    writer = csv.DictWriter(file, fieldnames=colunas)
    writer.writeheader()
    writer.writerows(dados)
```

---

## 🧪 5. Script Completo Demonstrativo

Crie um arquivo chamado `08_avancado_anti_bot_export.py`:

```python
# ==============================================================================
# SCRIPT: 08_avancado_anti_bot_export.py
# OBJETIVO: Demonstrar modo Headless, bypass de detecção e exportação CSV/JSON.
# SITE ALVO: http://books.toscrape.com/
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException
import json
import csv
import time

def executar_scraper_avancado():
    print("🛠️ Configurando ChromeOptions (Headless + Evasão de Automação)...")
    
    options = Options()
    # Executar sem abrir a janela do navegador
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    
    # Evasão simples de flags
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36")

    driver = webdriver.Chrome(options=options)

    # Injeta script para mascarar o navigator.webdriver
    driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
        "source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
    })

    lista_produtos = []

    try:
        url = "http://books.toscrape.com/"
        print(f"🌐 [Headless Mode] Acessando: {url}")
        driver.get(url)

        # Captura os artigos de produtos
        elementos_livros = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")
        print(f"📦 Total de itens encontrados na página: {len(elementos_livros)}")

        for item in elementos_livros:
            try:
                # Título
                elem_link = item.find_element(By.CSS_SELECTOR, "h3 > a")
                titulo = elem_link.get_attribute("title")
                
                # Preço
                preco = item.find_element(By.CLASS_NAME, "price_color").text
                
                # Avaliação de Estrelas (classe CSS contida no <p class="star-rating Three">)
                elem_star = item.find_element(By.CSS_SELECTOR, "p.star-rating")
                # Extrai as classes CSS e identifica a nota em inglês (One, Two, Three, etc.)
                classes = elem_star.get_attribute("class").split()
                avaliacao = [c for c in classes if c != "star-rating"][0]

                # Adiciona ao dicionário de resultados
                lista_produtos.append({
                    "titulo": titulo,
                    "preco": preco,
                    "avaliacao": avaliacao
                })

            except NoSuchElementException as e_item:
                print(f"⚠️ Erro ao extrair item individual: {e_item}")

        print(f"✅ Extração de {len(lista_produtos)} produtos concluída com sucesso!")

        # ----------------------------------------------------------------------
        # SALVANDO OS DADOS EM JSON
        # ----------------------------------------------------------------------
        nome_json = "livros_extraidos.json"
        with open(nome_json, "w", encoding="utf-8") as f_json:
            json.dump(lista_produtos, f_json, ensure_ascii=False, indent=4)
        print(f"💾 Dados salvos com sucesso no arquivo JSON: '{nome_json}'")

        # ----------------------------------------------------------------------
        # SALVANDO OS DADOS EM CSV
        # ----------------------------------------------------------------------
        nome_csv = "livros_extraidos.csv"
        with open(nome_csv, "w", newline="", encoding="utf-8") as f_csv:
            writer = csv.DictWriter(f_csv, fieldnames=["titulo", "preco", "avaliacao"])
            writer.writeheader()
            writer.writerows(lista_produtos)
        print(f"💾 Dados salvos com sucesso no arquivo CSV: '{nome_csv}'")

    except Exception as e:
        print(f"❌ Erro na execução principal: {e}")

    finally:
        driver.quit()
        print("🛑 Sessão de scraping finalizada.")

if __name__ == "__main__":
    executar_scraper_avancado()
```

---

## 📌 Exercícios Propostos

1. Modifique o script acima para adicionar um campo `"data_raspagem"` contendo a data e hora atual da execução (dica: use o módulo `datetime` nativo do Python).
2. Abra o arquivo CSV ou JSON gerado e confirme se os caracteres acentuados foram gravados corretamente graças ao parâmetro `encoding="utf-8"`.

---

[← Módulo Anterior](../07-execucao-javascript-e-scroll/README.md) | [Ir para o Módulo 09 →](../09-projeto-pratico-completo/README.md)
