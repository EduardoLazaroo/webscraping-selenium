# Módulo 07: Execução de JavaScript e Técnicas de Scroll Dinâmico no Google Colab

Em muitas situações reais de Web Scraping, os métodos tradicionais encontram barreiras: elementos cobertos por banners, botões fora do campo de visão ou páginas que utilizam **Scroll Infinito** (onde novos conteúdos só carregam à medida que a rolagem ocorre).

Neste módulo, aprenderemos a injetar código **JavaScript direto no navegador** através do método `execute_script()` no Google Colab.

---

## ⚡ 1. O Método `driver.execute_script()`

O método `driver.execute_script()` executa um script JavaScript síncrono no contexto da página carregada.

### Exemplos de Uso:

```python
# Passando um elemento Python para o JavaScript (arguments[0])
elemento_botao = driver.find_element(By.ID, "meu_botao")

# Clique forçado via JS (ignora bloqueios de overlay visual)
driver.execute_script("arguments[0].click();", elemento_botao)
```

---

## 🎯 2. Casos de Uso Frequentes no Scraping

### A. Clique Forçado (Bypass de `ElementClickInterceptedException`)
```python
driver.execute_script("arguments[0].click();", elemento)
```

### B. Destacar Elementos Visualmente (Útil para Screenshots no Colab)
```python
driver.execute_script("arguments[0].style.border='3px solid red';", elemento)
```

### C. Remover Elementos / Modais Indesejados
```python
driver.execute_script("arguments[0].remove();", modal_banner)
```

---

## 📜 3. Técnicas de Rolagem de Página (Scroll)

- **Rolar uma quantidade fixa de Pixels:**
  ```python
  driver.execute_script("window.scrollBy(0, 600);")
  ```

- **Rolar até um elemento específico ficar visível:**
  ```python
  driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", elemento)
  ```

- **Rolar até o fim absoluto da página:**
  ```python
  driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
  ```

---

## 🔄 4. Algoritmo de Scroll Infinito no Colab

```python
def raspar_scroll_infinito(driver, limite_tentativas=5, tempo_espera=2):
    altura_anterior = driver.execute_script("return document.body.scrollHeight")

    for i in range(limite_tentativas):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(tempo_espera)

        nova_altura = driver.execute_script("return document.body.scrollHeight")
        if nova_altura == altura_anterior:
            print("🏁 Final do conteúdo alcançado!")
            break
        altura_anterior = nova_altura
```

---

## 🧪 5. Script Completo Demonstrativo no Colab (`07_javascript_e_scroll.py`)

```python
# ==============================================================================
# SCRIPT: 07_javascript_e_scroll.py
# OBJETIVO: Injeção de JS e Scroll Infinito no Google Colab.
# SITE ALVO: https://quotes.toscrape.com/scroll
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

def testar_javascript_e_scroll():
    print("🚀 Inicializando o navegador no Google Colab...")
    driver = criar_driver()

    try:
        url = "https://quotes.toscrape.com/scroll"
        print(f"🌐 Acessando site de Quotes com Scroll Infinito: {url}")
        driver.get(url)

        time.sleep(1)

        # 1. Destaque via JS
        primeira_citacao = driver.find_element(By.CLASS_NAME, "quote")
        print("🎨 Destacando a primeira citação com borda vermelha e fundo amarelo...")
        driver.execute_script(
            "arguments[0].style.border='4px solid red';"
            "arguments[0].style.backgroundColor='yellow';",
            primeira_citacao
        )

        # 2. Loop de Scroll Infinito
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
            print(f"   📊 Citações carregadas no DOM: {len(quotes_carregadas)}")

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
```

---

## 📌 Exercício Proposto no Colab

1. Execute o script de Scroll Infinito no Colab.
2. Armazene todas as citações e autores em uma lista de dicionários `[{"texto": ..., "autor": ...}]`.
3. Imprima a contagem de citações por autor.

---

[← Módulo Anterior](../06-janelas-frames-e-alertas/README.md) | [Ir para o Módulo 08 →](../08-avancado-boas-praticas-anti-bot/README.md)
