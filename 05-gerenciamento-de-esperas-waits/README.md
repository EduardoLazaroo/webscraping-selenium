# Módulo 05: Gerenciamento de Esperas (Implicit vs Explicit Waits) no Google Colab

Um dos maiores desafios no Web Scraping é lidar com a velocidade assíncrona de carregamento dos sites (como em aplicações feitas em React, Vue ou com requisições AJAX). Como o Google Colab roda em servidores em nuvem com latências de rede variáveis, gerenciar esperas de forma profissional é obrigatório para evitar erros como `NoSuchElementException` ou `TimeoutException`.

Neste módulo, você aprenderá por que **evitar `time.sleep()`** e como dominar as **Esperas Explícitas** com o `WebDriverWait`.

---

## 🛑 1. O Problema do `time.sleep()`

O comando `time.sleep(5)` faz o Python congelar cegamente pelo tempo especificado, sem verificar o estado da página:

- **Se o site carregar em 0.3s**: Você desperdiçou 4.7s à toa (em centenas de requisições, isso acumula minutos/horas).
- **Se o servidor demorar 5.1s**: O seu script falhará com erro mesmo tendo esperado 5 segundos!

---

## ⏳ 2. Espera Implícita (`implicitly_wait`)

A **Espera Implícita** instrui o Selenium a tentar localizar qualquer elemento por até X segundos antes de lançar erro:

```python
# Define 10 segundos de tolerância global
driver.implicitly_wait(10)
```

### Limitação:
Ela apenas aguarda a presença da tag no HTML, mas NÃO garante que o elemento esteja visível, habilitado ou pronto para clique.

---

## 🎯 3. Espera Explícita (`WebDriverWait` + `expected_conditions`)

A **Espera Explícita** é a **boa prática padrão da indústria**. Ela aguarda até que uma condição específica seja satisfeita (ex: *"aguarde até o botão ficar clicável"* ou *"aguarde o ícone de carregamento sumir"*).

### Módulos Obrigatórios:
```python
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
```

### Sintaxe Básica:
```python
# Aguarda até 15 segundos para que o botão fique clicável
wait = WebDriverWait(driver, 15)
botao = wait.until(
    EC.element_to_be_clickable((By.ID, "btn-confirmar"))
)
botao.click()
```

---

## 📑 4. Principais Condições Esperadas (`expected_conditions`)

| Condição (`EC`) | Descrição |
|---|---|
| `presence_of_element_located((By, "valor"))` | Garante que o elemento exista na árvore DOM do HTML. |
| `visibility_of_element_located((By, "valor"))` | Garante que o elemento exista e esteja visível na tela. |
| `element_to_be_clickable((By, "valor"))` | Garante que o elemento esteja visível e habilitado para cliques. |
| `invisibility_of_element_located((By, "valor"))` | Aguarda até que um elemento (ex: spinner de carregamento) desapareça. |
| `text_to_be_present_in_element((By, "valor"), "texto")` | Aguarda até que determinado texto surja dentro do elemento. |

---

## 🧪 5. Script Completo Demonstrativo no Colab (`05_gerenciamento_esperas.py`)

```python
# ==============================================================================
# SCRIPT: 05_gerenciamento_esperas.py
# OBJETIVO: WebDriverWait e Expected Conditions no Google Colab.
# SITE ALVO: https://the-internet.herokuapp.com/dynamic_loading/1
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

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

def testar_esperas_explicitas():
    print("🚀 Inicializando o navegador no Google Colab...")
    driver = criar_driver()

    try:
        url = "https://the-internet.herokuapp.com/dynamic_loading/1"
        print(f"🌐 Acessando site com carregamento AJAX: {url}")
        driver.get(url)

        # Cria objeto de espera de até 15 segundos
        wait = WebDriverWait(driver, 15)
        
        # 1. Aguarda o botão Start ser clicável e clica
        botao_start = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//div[@id='start']/button"))
        )
        print("🔘 Clicando no botão 'Start'...")
        botao_start.click()

        # 2. Aguarda a barra/spinner de loading desaparecer
        print("⏳ Aguardando a barra de carregamento (spinner) sumir...")
        wait.until(
            EC.invisibility_of_element_located((By.ID, "loading"))
        )
        print("✅ Carregamento assíncrono finalizado!")

        # 3. Aguarda o texto de resposta ficar visível
        print("🔍 Aguardando a mensagem oculta 'Hello World!' surgir...")
        texto_resultado = wait.until(
            EC.visibility_of_element_located((By.XPATH, "//div[@id='finish']/h4"))
        )

        print(f"🎉 Texto capturado com sucesso: '{texto_resultado.text}'")

    except Exception as e:
        print(f"❌ Erro de Timeout ou falha na espera: {e}")

    finally:
        print("\n🛑 Encerrando o driver no Colab...")
        driver.quit()

if __name__ == "__main__":
    testar_esperas_explicitas()
```

---

## 📌 Exercício Proposto no Colab

1. Acesse `https://the-internet.herokuapp.com/dynamic_controls`.
2. Clique no botão "Remove".
3. Use o `WebDriverWait` com `EC.invisibility_of_element_located` para aguardar o checkbox sumir e confirme a mensagem "It's gone!" com `EC.text_to_be_present_in_element`.

---

[← Módulo Anterior](../04-interacoes-e-formularios/README.md) | [Ir para o Módulo 06 →](../06-janelas-frames-e-alertas/README.md)
