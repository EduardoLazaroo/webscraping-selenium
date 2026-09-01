# Módulo 03: Localização de Elementos no DOM (HTML)

O coração do Web Scraping e da automação web é a capacidade de **localizar elementos específicos** dentro de uma página HTML (como botões, campos de texto, tabelas, links e títulos). Neste módulo, aprenderemos a utilizar a classe `By` e dominaremos as duas ferramentas mais poderosas da Web: **XPATH** e **CSS Selectors**.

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
   - **NÃO lança exceção** se não encontrar nada; simplesmente retorna uma lista vazia (`[]`). Excelente para verificar se um elemento existe ou para coletar tabelas/listas de itens!

---

## 🔍 2. As Estratégias de Localização Básicas

| Estratégia | Exemplo no HTML | Sintaxe em Python |
|---|---|---|
| **By.ID** | `<input id="email_user">` | `driver.find_element(By.ID, "email_user")` |
| **By.NAME** | `<input name="senha">` | `driver.find_element(By.NAME, "senha")` |
| **By.CLASS_NAME** | `<button class="btn-login">` | `driver.find_element(By.CLASS_NAME, "btn-login")` |
| **By.TAG_NAME** | `<h1>Título</h1>` | `driver.find_elements(By.TAG_NAME, "h1")` |
| **By.LINK_TEXT** | `<a href="#">Contato</a>` | `driver.find_element(By.LINK_TEXT, "Contato")` |
| **By.PARTIAL_LINK_TEXT**| `<a href="#">Ver Termos</a>` | `driver.find_element(By.PARTIAL_LINK_TEXT, "Termos")` |

---

## 🚀 3. O Guia Definitivo de XPATH

**XPATH (XML Path Language)** é uma linguagem de consulta utilizada para navegar através de elementos e atributos em um documento XML/HTML. É a ferramenta de localização mais flexível e poderosa do Selenium.

### 🛑 XPATH Absoluto vs Relativo
- **Absoluto (NÃO RECOMENDADO)**: `/html/body/div[1]/div[2]/form/input[1]`
  - *Problema*: Se qualquer div for adicionada ou alterada pelo site, seu código quebra imediatamente!
- **Relativo (RECOMENDADO)**: `//input[@id='username']`
  - *Vantagem*: Procura diretamente o elemento em qualquer lugar da página.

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

## 🎨 4. O Guia Definitivo de CSS Selectors

O **CSS Selector** é a mesma sintaxe que os desenvolvedores web usam para estilizar páginas. É extremamente rápido e legível.

| Alvo | Sintaxe CSS | Exemplo em Python |
|---|---|---|
| **Por ID (`#`)** | `#sobrenome` | `driver.find_element(By.CSS_SELECTOR, "#sobrenome")` |
| **Por Classe (`.`)** | `.btn-primary` | `driver.find_element(By.CSS_SELECTOR, ".btn-primary")` |
| **Por Atributo** | `input[name='search']` | `driver.find_element(By.CSS_SELECTOR, "input[name='search']")` |
| **Múltiplas Classes** | `.card.featured.active` | `driver.find_element(By.CSS_SELECTOR, ".card.featured.active")` |
| **Hierarquia Direta** | `ul.menu > li > a` | `driver.find_elements(By.CSS_SELECTOR, "ul.menu > li > a")` |

---

## 🧪 5. Script Prático Demonstrativo

Neste exemplo, vamos navegar até a loja de demonstração [Books to Scrape](http://books.toscrape.com/) (um site público feito especialmente para treinar scraping) e aplicar todas as técnicas de localização.

Crie um arquivo chamado `03_localizando_elementos.py`:

```python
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

        # ----------------------------------------------------------------------
        # 1. Localizando elemento por TAG_NAME e obtendo texto
        # ----------------------------------------------------------------------
        header_h1 = driver.find_element(By.TAG_NAME, "h1")
        print(f"1. [TAG_NAME] Título H1 do site: '{header_h1.text}'")

        # ----------------------------------------------------------------------
        # 2. Localizando elemento por CLASS_NAME
        # ----------------------------------------------------------------------
        alerta_info = driver.find_element(By.CLASS_NAME, "alert-warning")
        print(f"2. [CLASS_NAME] Texto do aviso: '{alerta_info.text.strip()}'")

        # ----------------------------------------------------------------------
        # 3. Localizando link por LINK_TEXT
        # ----------------------------------------------------------------------
        link_travel = driver.find_element(By.LINK_TEXT, "Travel")
        print(f"3. [LINK_TEXT] Texto do Link: '{link_travel.text}' | URL: {link_travel.get_attribute('href')}")

        # ----------------------------------------------------------------------
        # 4. Localizando múltiplos elementos com find_elements
        # ----------------------------------------------------------------------
        # Encontra todas as tags <article> com a classe 'product_pod' (livros na página)
        livros = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")
        print(f"\n4. [find_elements] Total de livros encontrados na página inicial: {len(livros)}")

        print("\n--- 📚 Extraindo dados dos 3 primeiros livros com XPATH e CSS ---")
        for i, livro in enumerate(livros[:3], start=1):
            # Usamos o próprio elemento 'livro' como ponto de partida para a busca interna!
            
            # Título do livro via CSS Selector relativo
            titulo_elem = livro.find_element(By.CSS_SELECTOR, "h3 > a")
            titulo = titulo_elem.get_attribute("title")
            
            # Preço do livro via XPATH relativo (note o ponto '.' no início do XPATH para indicar busca relativa!)
            preco_elem = livro.find_element(By.XPATH, ".//p[@class='price_color']")
            preco = preco_elem.text

            # Status de disponibilidade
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
```

---

## 💡 Dica de Ouro: Como Inspecionar Elementos no Google Chrome

1. Abra o site no Chrome.
2. Clique com o **botão direito do mouse** sobre qualquer elemento (botão, imagem ou texto) e selecione **Inspecionar** (ou aperte `F12`).
3. No painel DevTools que abrir:
   - Pressione `Ctrl + F` (ou `Cmd + F` no Mac) na aba *Elements*.
   - Digite seu **XPATH** ou **CSS Selector** na caixa de busca para testar se ele encontra o elemento exato antes de colocar no seu código Python!

---

## 📌 Exercícios Propostos

1. No site `http://books.toscrape.com/`, crie um XPATH para encontrar a categoria "Science Fiction" na barra lateral esquerda.
2. Escreva um script usando `find_elements` que percorra a lista de categorias laterais e imprima o nome de todas no terminal.

---

[← Módulo Anterior](../02-fundamentos-navegacao/README.md) | [Ir para o Módulo 04 →](../04-interacoes-e-formularios/README.md)
