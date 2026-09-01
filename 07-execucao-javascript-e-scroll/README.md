# Módulo 07: Execução de JavaScript e Técnicas de Scroll Dinâmico

Em muitas situações reais de Web Scraping, os métodos padrão do Selenium encontram limitações: elementos podem estar ocultos atrás de anúncios, botões podem estar fora do campo de visão da janela (viewable area) ou a página utiliza **Scroll Infinito** (onde novos conteúdos só carregam quando você rola a página para baixo).

Neste módulo, aprenderemos a injetar código **JavaScript direto no navegador** através do método `execute_script()` para resolver esses problemas avançados.

---

## ⚡ 1. O Poder do `driver.execute_script()`

O método `driver.execute_script()` executa um trecho de código JavaScript síncrono no contexto da janela ativa.

### Sintaxe Básica e Argumentos:

```python
# Executa um alerta nativo
driver.execute_script("alert('Mensagem vinda do Python!');")

# Passando elementos Python como argumentos para o JavaScript (arguments[0])
elemento = driver.find_element(By.ID, "meu_botao")

# Clique forçado via JavaScript (ignora bloqueios de overlay CSS)
driver.execute_script("arguments[0].click();", elemento)
```

---

## 🎯 2. Casos de Uso Frequentes do JavaScript no Scraping

### A. Clique Forçado (Bypass de `ElementClickInterceptedException`)
Quando um popup, modal ou spinner transparente cobre seu botão, o clique normal do Selenium falha. O JS clica diretamente na árvore DOM:

```python
driver.execute_script("arguments[0].click();", elemento_botao)
```

### B. Destacar Elementos Visualmente (Debugging)
Muito útil para gravar aulas ou testar se o elemento certo foi localizado. Desenha uma borda vermelha ao redor do elemento:

```python
driver.execute_script("arguments[0].style.border='3px solid red'", elemento)
```

### C. Alterar Atributos ou Remover Elementos da Tela
Remover modais/banners que atrapalham a raspagem:

```python
driver.execute_script("arguments[0].remove();", modal_anuncio)
```

---

## 📜 3. Técnicas de Rolagem de Página (Scroll)

### A. Rolar uma quantidade específica de Pixels:
```python
# Rola 500 pixels para baixo
driver.execute_script("window.scrollBy(0, 500);")
```

### B. Rolar até um Elemento Ficar Visível:
```python
elemento_tabela = driver.find_element(By.ID, "tabela-precos")

# Traz o elemento para o topo do campo de visão da tela
driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", elemento_tabela)
```

### C. Rolar até o Fim Absoluto da Página:
```python
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
```

---

## 🔄 4. Algoritmo de Scroll Infinito (Infinite Scroll)

Redes sociais (como Twitter, Instagram e LinkedIn) ou lojas virtuais carregam novos itens assincronamente à medida que a página é rolada. 

Para raspar todos os dados, utilizamos um loop em Python que rola a página, aguarda novos dados carregarem e compara a altura total do documento até que a altura pare de crescer:

```python
def raspar_scroll_infinito(driver, pause_time=2):
    # Pega a altura inicial da página
    last_height = driver.execute_script("return document.body.scrollHeight")

    while True:
        # 1. Rola até o final da página
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

        # 2. Aguarda os novos itens carregarem
        time.sleep(pause_time)

        # 3. Calcula a nova altura da página após o scroll
        new_height = driver.execute_script("return document.body.scrollHeight")

        # 4. Se a altura não mudou, significa que chegamos ao fim do feed
        if new_height == last_height:
            print("🏁 Fim da página alcançado!")
            break
            
        last_height = new_height
```

---

## 🧪 5. Script Completo Demonstrativo

Crie um arquivo chamado `07_javascript_e_scroll.py`:

```python
# ==============================================================================
# SCRIPT: 07_javascript_e_scroll.py
# OBJETIVO: Demonstrar injeção de JS, clique forçado, destaque e Scroll Infinito.
# SITE ALVO: https://quotes.toscrape.com/scroll
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def testar_javascript_e_scroll():
    print("🚀 Inicializando o navegador...")
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        # Site de citações com Scroll Infinito ativado!
        url = "https://quotes.toscrape.com/scroll"
        print(f"🌐 Acessando site de Quotes com Scroll Infinito: {url}")
        driver.get(url)

        time.sleep(2)

        # ----------------------------------------------------------------------
        # 1. Destaque Visual em Elementos via JavaScript
        # ----------------------------------------------------------------------
        primeira_citacao = driver.find_element(By.CLASS_NAME, "quote")
        print("🎨 Destacando a primeira citação com borda vermelha e fundo amarelo...")
        driver.execute_script(
            "arguments[0].style.border='4px solid red';"
            "arguments[0].style.backgroundColor='yellow';",
            primeira_citacao
        )
        time.sleep(2)

        # ----------------------------------------------------------------------
        # 2. Executando Algoritmo de Scroll Infinito
        # ----------------------------------------------------------------------
        print("\n🔄 Iniciando raspagem com Scroll Infinito...")
        
        limite_tentativas = 5 # Limite para a aula não rodar infinitamente
        tentativa = 0

        altura_anterior = driver.execute_script("return document.body.scrollHeight")

        while tentativa < limite_tentativas:
            tentativa += 1
            print(f"📜 Rolando a página (Passo {tentativa}/{limite_tentativas})...")
            
            # Rola para o final da página
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            
            # Pausa para dar tempo da requisição AJAX retornar com novas quotes
            time.sleep(2)

            # Verifica a nova altura
            nova_altura = driver.execute_script("return document.body.scrollHeight")
            
            # Conta quantas citações já estão visíveis no DOM
            quotes_carregadas = driver.find_elements(By.CLASS_NAME, "quote")
            print(f"   📊 Total de citações carregadas no DOM agora: {len(quotes_carregadas)}")

            if nova_altura == altura_anterior:
                print("🏁 Chegamos ao final absoluto de todas as quotes!")
                break
                
            altura_anterior = nova_altura

        # ----------------------------------------------------------------------
        # 3. Extraindo os dados após o Scroll ter carregado tudo
        # ----------------------------------------------------------------------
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
        print("\n🛑 Fechando o navegador...")
        driver.quit()

if __name__ == "__main__":
    testar_javascript_e_scroll()
```

---

## 📌 Exercício Proposto

1. Desenvolva um script para acessar um portal de notícias de sua preferência.
2. Escreva uma função que role a página suavemente para baixo em blocos de 300px (`window.scrollBy(0, 300)`).
3. Ao encontrar uma imagem ou notícia com um título específico, destaque-a com uma borda azul usando `execute_script()`.

---

[← Módulo Anterior](../06-janelas-frames-e-alertas/README.md) | [Ir para o Módulo 08 →](../08-avancado-boas-praticas-anti-bot/README.md)
