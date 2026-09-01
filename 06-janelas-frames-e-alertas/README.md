# Módulo 06: Manipulação de iFrames, Múltiplas Abas/Janelas e Alertas JavaScript

Durante o scraping de sistemas web complexos (como painéis administrativos, gateways de pagamento, dashboards e sistemas legados), é muito comum encontrar **iFrames**, **abertura de novas abas** e **popups/alertas do navegador**. 

Neste módulo, você aprenderá a alternar o foco do Selenium para interagir com esses elementos isolados.

---

## 🖼️ 1. Trabalhando com iFrames (`<iframe>`)

Um **iFrame** é essencialmente um documento HTML incorporado dentro de outro documento HTML. 

### 🛑 O erro clássico:
Se você tentar usar `driver.find_element()` em um botão que está dentro de um iFrame sem antes mudar o foco do Selenium para ele, o Selenium lançará o erro `NoSuchElementException`, mesmo que o botão esteja visível na sua tela!

### Sintaxe de Mudança de Foco para iFrame:

```python
# 1. Alternar foco por ID ou Name do iFrame
driver.switch_to.frame("id_do_iframe")

# 2. Alternar foco usando o WebElement
iframe_elem = driver.find_element(By.XPATH, "//iframe[@class='widget']")
driver.switch_to.frame(iframe_elem)

# 3. Mudar foco usando o Índice (0 = primeiro iframe da página)
driver.switch_to.frame(0)
```

### 🔙 Como Sair do iFrame e Voltar ao HTML Principal:
Após terminar as interações dentro do iFrame, você **DEVE** retornar ao documento principal:

```python
# Retorna para o HTML raiz (Documento Principal)
driver.switch_to.default_content()

# Retorna para o iFrame pai (caso haja iFrames aninhados)
driver.switch_to.parent_frame()
```

---

## 🗔 2. Gerenciando Múltiplas Abas e Janelas (`window_handles`)

Quando um clique abre um link em uma nova aba (`target="_blank"`), o Selenium **mantém o foco na aba antiga** até que você ordene explicitamente a troca de janela.

### Conceitos Chave:
- `driver.current_window_handle`: ID único da aba em que o Selenium está focado no momento.
- `driver.window_handles`: Lista contendo os IDs de **todas as abas/janelas abertas**.

### Como Alternar Entre Abas:

```python
# Salva a aba inicial
aba_principal = driver.current_window_handle

# Executa uma ação que abre uma nova aba...
driver.find_element(By.ID, "abrir-link").click()

# Percorre todas as abas abertas até encontrar a nova
for aba in driver.window_handles:
    if aba != aba_principal:
        driver.switch_to.window(aba)
        break

# Agora o Selenium está controlando a nova aba!
print(f"Título da nova aba: {driver.title}")

# Fechar a aba nova e voltar para a principal
driver.close() # Fecha a aba atual
driver.switch_to.window(aba_principal) # Volta o foco para a inicial
```

### 🚀 Criando Novas Abas Diretamente (Recurso Selenium 4):
```python
# Abre e muda o foco para uma nova aba vazia
driver.switch_to.new_window('tab')

# Abre e muda o foco para uma nova janela separada
driver.switch_to.new_window('window')
```

---

## 🚨 3. Interceptando Alertas JavaScript (Alerts)

Alertas nativos do navegador (criados via `alert()`, `confirm()` ou `prompt()` no JS) bloqueiam a navegação até serem respondidos. O Selenium possui o módulo `switch_to.alert` para tratá-los:

```python
# Muda o foco para o Alerta ativo na tela
alerta = driver.switch_to.alert

# Lê a mensagem impressa no alerta
texto_alerta = alerta.text
print(f"Mensagem do alerta: {texto_alerta}")

# Clica em 'OK' / 'Aceitar'
alerta.accept()

# Clica em 'Cancelar' (em alertas do tipo confirm)
alerta.dismiss()

# Digita um texto em alertas do tipo prompt
alerta.send_keys("Meu nome é Selenium")
alerta.accept()
```

---

## 🧪 4. Script Completo Demonstrativo

Crie um arquivo chamado `06_iframes_janelas_alertas.py` e rode o código abaixo:

```python
# ==============================================================================
# SCRIPT: 06_iframes_janelas_alertas.py
# OBJETIVO: Demonstrar uso de iFrames, troca de abas e alertas nativos JS.
# SITE ALVO: https://the-internet.herokuapp.com
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def testar_janelas_e_frames():
    print("🚀 Inicializando o navegador...")
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        # ----------------------------------------------------------------------
        # 1. TESTE COM IFRAMES
        # ----------------------------------------------------------------------
        url_iframe = "https://the-internet.herokuapp.com/iframe"
        print(f"🌐 Acessando página com iFrame: {url_iframe}")
        driver.get(url_iframe)

        wait = WebDriverWait(driver, 10)

        # Mudar foco para o iFrame de editor WYSIWYG
        # O iFrame neste site tem o ID 'mce_0_ifr'
        print("🔄 Alternando foco para o iFrame 'mce_0_ifr'...")
        driver.switch_to.frame("mce_0_ifr")

        # Localiza o corpo do texto dentro do iFrame
        corpo_editor = driver.find_element(By.ID, "tinymce")
        print(f"📖 Texto atual dentro do iFrame: '{corpo_editor.text}'")

        # Limpa o texto original e digita um novo texto
        corpo_editor.clear()
        corpo_editor.send_keys("Olá alunos! Este texto foi digitado DENTRO de um iFrame usando Selenium 4!")
        time.sleep(2)

        # RETORNAR ao documento principal (Fundamental!)
        print("🔙 Voltando o foco para a página principal...")
        driver.switch_to.default_content()

        # ----------------------------------------------------------------------
        # 2. TESTE COM MÚLTIPLAS ABAS / JANELAS
        # ----------------------------------------------------------------------
        url_windows = "https://the-internet.herokuapp.com/windows"
        print(f"\n🌐 Acessando página de múltiplas janelas: {url_windows}")
        driver.get(url_windows)

        aba_original = driver.current_window_handle
        print(f"🆔 ID da aba original: {aba_original}")

        # Clica no link que abre uma nova aba
        driver.find_element(By.LINK_TEXT, "Click Here").click()
        time.sleep(1)

        # Alterna para a nova aba
        print("🔄 Alternando foco para a nova aba criada...")
        for handle in driver.window_handles:
            if handle != aba_original:
                driver.switch_to.window(handle)
                break

        # Captura o texto na nova aba
        texto_nova_aba = driver.find_element(By.TAG_NAME, "h3").text
        print(f"✅ Texto encontrado na nova aba: '{texto_nova_aba}'")
        print(f"📌 Título da nova aba: '{driver.title}'")

        # Fecha a nova aba e retorna para a original
        print("🛑 Fechando a nova aba e voltando para a inicial...")
        driver.close()
        driver.switch_to.window(aba_original)

        # ----------------------------------------------------------------------
        # 3. TESTE COM ALERTAS JAVASCRIPT
        # ----------------------------------------------------------------------
        url_alerts = "https://the-internet.herokuapp.com/javascript_alerts"
        print(f"\n🌐 Acessando página de Alertas JS: {url_alerts}")
        driver.get(url_alerts)

        # Dispara um alerta do tipo JS Confirm
        driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']").click()
        
        # Espera o alerta estar presente
        wait.until(EC.alert_is_present())
        alerta = driver.switch_to.alert
        print(f"🚨 Alerta detectado com o texto: '{alerta.text}'")

        # Clica em OK
        print("👍 Pressionando 'OK' no alerta...")
        alerta.accept()

        resultado = driver.find_element(By.ID, "result").text
        print(f"✅ Resultado na página: '{resultado}'")

        time.sleep(2)

    except Exception as e:
        print(f"❌ Erro ocorrido: {e}")

    finally:
        print("\n🛑 Encerra o driver...")
        driver.quit()

if __name__ == "__main__":
    testar_janelas_e_frames()
```

---

## 📌 Exercícios Propostos

1. Acesse o site `https://the-internet.herokuapp.com/javascript_alerts`.
2. Clique no botão "Click for JS Prompt".
3. Use o Selenium para interceptá-lo, digite seu nome no prompt e clique em Aceitar (`accept()`).
4. Valide se a mensagem exibida na div `#result` contém seu nome.

---

[← Módulo Anterior](../05-gerenciamento-de-esperas-waits/README.md) | [Ir para o Módulo 07 →](../07-execucao-javascript-e-scroll/README.md)
