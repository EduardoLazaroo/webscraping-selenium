# Módulo 03: Localização de Elementos no DOM (HTML) no Google Colab

O coração do Web Scraping é a capacidade de **localizar elementos específicos** dentro de uma página HTML (como botões, campos de texto, tabelas, links, títulos e preços). Neste módulo, aprenderemos a utilizar a classe `By` e dominaremos as duas ferramentas mais poderosas da Web: **XPATH** e **CSS Selectors** diretamente no Google Colab.

---

## 🎯 1. A Classe `By` e os Métodos de Busca

Para encontrar elementos no Selenium 4, importamos o módulo `By`:

```python
from selenium.webdriver.common.by import By
```

O Selenium fornece dois métodos principais no objeto `driver`:

1. **`driver.find_element(By, "valor")`**:
   - Retorna o **primeiro elemento** encontrado que corresponda ao critério.
   - **Lança uma exceção** (`NoSuchElementException`) se nenhum elemento for encontrado.

2. **`driver.find_elements(By, "valor")`**:
   - Retorna uma **lista de elementos** (`[WebElement, WebElement, ...]`).
   - **NÃO lança exceção** se não encontrar nada; simplesmente retorna uma lista vazia (`[]`). Excelente para verificar se um elemento existe ou para coletar listas de itens (ex: todos os livros da página).

---

## 🔍 2. Estratégias de Localização Básicas

| Estratégia | Exemplo no HTML | Sintaxe em Python |
|---|---|---|
| **By.ID** | `<input id="email_user">` | `driver.find_element(By.ID, "email_user")` |
| **By.NAME** | `<input name="senha">` | `driver.find_element(By.NAME, "senha")` |
| **By.CLASS_NAME** | `<button class="btn-login">` | `driver.find_element(By.CLASS_NAME, "btn-login")` |
| **By.TAG_NAME** | `<h1>Título</h1>` | `driver.find_elements(By.TAG_NAME, "h1")` |
| **By.LINK_TEXT** | `<a href="#">Contato</a>` | `driver.find_element(By.LINK_TEXT, "Contato")` |
| **By.PARTIAL_LINK_TEXT**| `<a href="#">Ver Termos</a>` | `driver.find_element(By.PARTIAL_LINK_TEXT, "Termos")` |

---

## 🚀 3. Guia Definitivo de XPATH

**XPATH (XML Path Language)** é uma linguagem de consulta utilizada para navegar através de elementos e atributos no documento HTML.

### 🛑 XPATH Absoluto vs Relativo
- **Absoluto (NÃO RECOMENDADO)**: `/html/body/div[1]/div[2]/form/input[1]`
  - *Problema*: Se qualquer `<div>` for adicionada ou alterada pelo site, seu código quebra imediatamente.
- **Relativo (RECOMENDADO)**: `//input[@id='username']`
  - *Vantagem*: Procura diretamente o elemento em qualquer lugar da árvore DOM.

### Sintaxes Essenciais de XPATH Relativo:

1. **Por Atributo Exato**:
   ```xpath
   //tag[@atributo='valor']
   //input[@type='email']
   //button[@data-testid='btn-submit']
   ```

2. **Qualquer Tag com Atributo (`*`)**:
   ```xpath
   //*[@id='header-logo']
   ```

3. **Por Texto Exato (`text()`)**:
   ```xpath
   //button[text()='Cadastrar']
   //a[text()='Esqueceu a senha?']
   ```

4. **Por Texto Parcial (`contains`)**:
   ```xpath
   //a[contains(text(), 'Política de Privacidade')]
   //div[contains(@class, 'card-produto')]
   ```

5. **Múltiplos Atributos (`and` / `or`)**:
   ```xpath
   //input[@type='text' and @name='usuario']
   ```

6. **Subindo para o Elemento Pai (`/..`)**:
   ```xpath
   //input[@id='email']/..
   ```

---

## 🎨 4. Guia Definitivo de CSS Selectors

O **CSS Selector** é extremamente rápido e conciso.

| Alvo | Sintaxe CSS | Exemplo em Python |
|---|---|---|
| **Por ID (`#`)** | `#sobrenome` | `driver.find_element(By.CSS_SELECTOR, "#sobrenome")` |
| **Por Classe (`.`)** | `.btn-primary` | `driver.find_element(By.CSS_SELECTOR, ".btn-primary")` |
| **Por Atributo** | `input[name='search']` | `driver.find_element(By.CSS_SELECTOR, "input[name='search']")` |
| **Múltiplas Classes** | `.card.featured.active` | `driver.find_element(By.CSS_SELECTOR, ".card.featured.active")` |
| **Hierarquia Direta** | `ul.menu > li > a` | `driver.find_elements(By.CSS_SELECTOR, "ul.menu > li > a")` |

---

## 🧪 5. Script Prático no Google Colab (`03_localizando_elementos.py`)

No site de treino [Books to Scrape](http://books.toscrape.com/):

```python
# ==============================================================================
# SCRIPT: 03_localizando_elementos.py
# OBJETIVO: Demonstrar By, XPATH e CSS Selectors no Google Colab.
# SITE ALVO: http://books.toscrape.com/
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

def criar_driver():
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

        # 1. Localizando por TAG_NAME
        header_h1 = driver.find_element(By.TAG_NAME, "h1")
        print(f"1. [TAG_NAME] Título H1: '{header_h1.text}'")

        # 2. Localizando por CLASS_NAME
        alerta_info = driver.find_element(By.CLASS_NAME, "alert-warning")
        print(f"2. [CLASS_NAME] Aviso: '{alerta_info.text.strip()}'")

        # 3. Localizando por LINK_TEXT
        link_travel = driver.find_element(By.LINK_TEXT, "Travel")
        print(f"3. [LINK_TEXT] Link: '{link_travel.text}' | URL: {link_travel.get_attribute('href')}")

        # 4. Localizando múltiplos elementos com find_elements e CSS Selector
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
        print("\n🛑 Navegador fechado no Colab.")

if __name__ == "__main__":
    executar_localizacao()
```

---

## 📌 Exercícios Propostos no Colab

1. No site `http://books.toscrape.com/`, crie um XPATH para localizar o link da categoria "Science Fiction" na barra lateral esquerda.
2. Escreva um script em uma célula do Colab usando `find_elements` que percorra todas as categorias laterais e imprima o nome e o link de cada uma.

---

[← Módulo Anterior](../02-fundamentos-navegacao/README.md) | [Ir para o Módulo 04 →](../04-interacoes-e-formularios/README.md)
