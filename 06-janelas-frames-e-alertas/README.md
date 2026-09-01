# Módulo 06: Manipulação de iFrames, Múltiplas Abas e Alertas JavaScript no Google Colab

Durante a raspagem de dados em portais corporativos, gateways de pagamento, dashboards e sistemas legados, é muito comum se deparar com **iFrames**, **abertura de novas abas** e **alertas nativos do navegador**. 

Neste módulo, aprenderemos a alternar o foco do Selenium para manipular esses contextos no Google Colab.

---

## 🖼️ 1. Trabalhando com iFrames (`<iframe>`)

Um **iFrame** é um documento HTML embutido dentro de outro HTML.

### 🛑 O Erro Clássico:
Tentar buscar um elemento dentro de um `<iframe>` sem alternar o foco gera o erro `NoSuchElementException`.

### Como Mudar o Foco para o iFrame:
```python
# 1. Por ID ou Name
driver.switch_to.frame("mce_0_ifr")

# 2. Por WebElement
iframe_elem = driver.find_element(By.XPATH, "//iframe[@class='editor']")
driver.switch_to.frame(iframe_elem)
```

### 🔙 Retornando ao Documento Principal:
Após interagir dentro do iFrame, você **deve** restaurar o foco para o HTML pai:
```python
driver.switch_to.default_content()
```

---

## 🗔 2. Gerenciando Múltiplas Abas (`window_handles`)

Quando um link abre em nova aba (`target="_blank"`), o Selenium mantém o foco na aba original até que ordenemos a troca:

```python
# ID da aba inicial
aba_original = driver.current_window_handle

# Clica no link que abre nova aba...
driver.find_element(By.LINK_TEXT, "Click Here").click()

# Alterna para a nova aba
for aba in driver.window_handles:
    if aba != aba_original:
        driver.switch_to.window(aba)
        break

print(f"Título da nova aba: {driver.title}")

# Fecha a nova aba e volta para a original
driver.close()
driver.switch_to.window(aba_original)
```

---

## 🚨 3. Interceptando Alertas JavaScript

Alertas nativos (`alert()`, `confirm()`, `prompt()`) bloqueiam o navegador até serem respondidos:

```python
# Muda o foco para o Alerta ativo
alerta = driver.switch_to.alert

# Lê a mensagem
print(alerta.text)

# Confirma (OK)
alerta.accept()

# Cancela
alerta.dismiss()
```

---

## 🧪 4. Script Completo Demonstrativo no Colab (`06_iframes_janelas_alertas.py`)

```python
# ==============================================================================
# SCRIPT: 06_iframes_janelas_alertas.py
# OBJETIVO: iFrames, abas e alertas JS no Google Colab.
# SITE ALVO: https://the-internet.herokuapp.com
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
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

def testar_janelas_e_frames():
    print("🚀 Inicializando o navegador no Google Colab...")
    driver = criar_driver()

    try:
        # 1. TESTE COM IFRAME
        url_iframe = "https://the-internet.herokuapp.com/iframe"
        print(f"🌐 Acessando página com iFrame: {url_iframe}")
        driver.get(url_iframe)

        wait = WebDriverWait(driver, 10)

        print("🔄 Alternando foco para o iFrame 'mce_0_ifr'...")
        driver.switch_to.frame("mce_0_ifr")

        corpo_editor = driver.find_element(By.ID, "tinymce")
        print(f"📖 Texto atual dentro do iFrame: '{corpo_editor.text}'")

        corpo_editor.clear()
        corpo_editor.send_keys("Olá Colab! Texto digitado dentro do iFrame.")

        print("🔙 Voltando foco para a página principal...")
        driver.switch_to.default_content()

        # 2. TESTE COM MÚLTIPLAS ABAS
        url_windows = "https://the-internet.herokuapp.com/windows"
        print(f"\n🌐 Acessando página de múltiplas janelas: {url_windows}")
        driver.get(url_windows)

        aba_original = driver.current_window_handle

        driver.find_element(By.LINK_TEXT, "Click Here").click()

        print("🔄 Alternando foco para a nova aba criada...")
        for handle in driver.window_handles:
            if handle != aba_original:
                driver.switch_to.window(handle)
                break

        texto_nova_aba = driver.find_element(By.TAG_NAME, "h3").text
        print(f"✅ Texto na nova aba: '{texto_nova_aba}'")
        print(f"📌 Título da nova aba: '{driver.title}'")

        driver.close()
        driver.switch_to.window(aba_original)

        # 3. TESTE COM ALERTA JAVASCRIPT
        url_alerts = "https://the-internet.herokuapp.com/javascript_alerts"
        print(f"\n🌐 Acessando página de Alertas JS: {url_alerts}")
        driver.get(url_alerts)

        driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']").click()
        
        wait.until(EC.alert_is_present())
        alerta = driver.switch_to.alert
        print(f"🚨 Alerta detectado: '{alerta.text}'")

        print("👍 Pressionando 'OK' no alerta...")
        alerta.accept()

        resultado = driver.find_element(By.ID, "result").text
        print(f"✅ Resultado na página: '{resultado}'")

    except Exception as e:
        print(f"❌ Erro ocorrido: {e}")

    finally:
        print("\n🛑 Encerrando o driver no Colab...")
        driver.quit()

if __name__ == "__main__":
    testar_janelas_e_frames()
```

---

## 📌 Exercícios Propostos no Colab

1. Acesse `https://the-internet.herokuapp.com/javascript_alerts`.
2. Clique no botão "Click for JS Prompt".
3. Digite seu nome no prompt com `alerta.send_keys("Meu Nome")` e dê `alerta.accept()`.
4. Valide se a mensagem de resultado na tela contém seu nome.

---

[← Módulo Anterior](../05-gerenciamento-de-esperas-waits/README.md) | [Ir para o Módulo 07 →](../07-execucao-javascript-e-scroll/README.md)
