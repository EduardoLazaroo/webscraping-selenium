# Módulo 04: Interações com Elementos, Formulários e Ações no Google Colab

Após localizar um elemento HTML na página, o próximo passo é interagir com ele. Neste módulo, aprenderemos como preencher campos de texto, enviar formulários, manipular menus Dropdown, marcar checkboxes e executar gestos de mouse com a classe `ActionChains` no Google Colab.

---

## 🎯 1. Métodos Básicos de Interação

No objeto `WebElement` retornado por `find_element()`, os métodos essenciais de interação são:

| Método | Descrição |
|---|---|
| `elemento.click()` | Simula o clique do mouse sobre o elemento. |
| `elemento.send_keys("texto")` | Digita o texto fornecido no campo de entrada. |
| `elemento.clear()` | Limpa todo o conteúdo de texto presente no campo de input. |

---

## ⌨️ 2. Enviando Teclas Especiais (`Keys`)

Para simular o pressionamento de teclas como `ENTER`, `TAB` ou `ESCAPE`, utilizamos o módulo `Keys`:

```python
from selenium.webdriver.common.keys import Keys

# Digita o termo de busca e pressiona a tecla ENTER
campo_busca.send_keys("Python Selenium" + Keys.ENTER)
```

---

## 📊 3. Manipulação de Dropdowns (`Select`)

Campos de seleção `<select>` são manipulados com a classe auxiliar `Select`:

```python
from selenium.webdriver.support.ui import Select

# 1. Localiza o elemento <select>
elemento_select = driver.find_element(By.ID, "dropdown")

# 2. Cria o objeto Select
select = Select(elemento_select)

# 3. Métodos para selecionar uma opção:
select.select_by_visible_text("Option 2")  # Pelo texto visível
select.select_by_value("1")                # Pelo atributo 'value' (<option value="1">)
select.select_by_index(1)                  # Pela posição numérica (0-indexed)
```

---

## 🖱️ 4. Ações Avançadas com `ActionChains`

A classe `ActionChains` permite encadear gestos de mouse e teclado, como passar o mouse por cima (Hover), arrastar e soltar (Drag and Drop) ou duplo clique:

```python
from selenium.webdriver import ActionChains

actions = ActionChains(driver)

# Passar o mouse sobre um elemento (Hover)
actions.move_to_element(elemento_avatar).perform()

# Duplo Clique
actions.double_click(elemento_texto).perform()

# Arrastar e Soltar (Drag and Drop)
actions.drag_and_drop(origem, destino).perform()
```

> **IMPORTANTE**: Lembre-se de sempre chamar `.perform()` no final para disparar as ações configuradas!

---

## 🔍 5. Verificando Estados dos Elementos (`is_*`)

- `elemento.is_displayed()`: Retorna `True` se o elemento estiver visível na renderização.
- `elemento.is_enabled()`: Retorna `True` se o botão ou input não estiver desabilitado (`disabled`).
- `elemento.is_selected()`: Retorna `True` se o Checkbox ou Radio Button estiver marcado.

---

## 🧪 6. Script Completo Demonstrativo no Google Colab (`04_interacoes_formularios.py`)

```python
# ==============================================================================
# SCRIPT: 04_interacoes_formularios.py
# OBJETIVO: Formulários, Select e ActionChains no Google Colab.
# SITE ALVO: https://the-internet.herokuapp.com
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver import ActionChains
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

def testar_interacoes():
    print("🚀 Inicializando o navegador no Google Colab...")
    driver = criar_driver()

    try:
        # 1. Digitação e limpeza de inputs
        url_input = "https://the-internet.herokuapp.com/inputs"
        print(f"🌐 Acessando página de inputs: {url_input}")
        driver.get(url_input)

        campo_numero = driver.find_element(By.TAG_NAME, "input")
        
        print("✍️ Digitando o número '12345'...")
        campo_numero.send_keys("12345")

        print("🧹 Limpando o campo...")
        campo_numero.clear()

        print("✍️ Digitando o número '98765'...")
        campo_numero.send_keys("98765")

        # 2. Manipulação de Dropdowns (<select>)
        url_dropdown = "https://the-internet.herokuapp.com/dropdown"
        print(f"\n🌐 Acessando página de Dropdown: {url_dropdown}")
        driver.get(url_dropdown)

        elemento_select = driver.find_element(By.ID, "dropdown")
        select = Select(elemento_select)

        todas_opcoes = select.options
        print(f"📌 Total de opções no Dropdown: {len(todas_opcoes)}")
        for op in todas_opcoes:
            print(f"   -> Opção: '{op.text}' | Valor: '{op.get_attribute('value')}'")

        print("👉 Selecionando 'Option 2' pelo texto visível...")
        select.select_by_visible_text("Option 2")

        print("👉 Selecionando 'Option 1' pelo índice...")
        select.select_by_index(1)

        # 3. Testando Hover (Mouseover) com ActionChains
        url_hovers = "https://the-internet.herokuapp.com/hovers"
        print(f"\n🌐 Acessando página de Hovers: {url_hovers}")
        driver.get(url_hovers)

        avatar_1 = driver.find_element(By.XPATH, "(//div[@class='figure'])[1]")

        actions = ActionChains(driver)
        print("🖱️ Passando o mouse (hover) sobre o primeiro avatar...")
        actions.move_to_element(avatar_1).perform()

        legenda = driver.find_element(By.XPATH, "(//div[@class='figcaption']/h5)[1]")
        print(f"✅ Texto da legenda revelado pelo hover: '{legenda.text}'")

    except Exception as e:
        print(f"❌ Erro durante as interações: {e}")

    finally:
        print("\n🛑 Fechando o navegador no Colab...")
        driver.quit()

if __name__ == "__main__":
    testar_interacoes()
```

---

## 📌 Exercícios Propostos no Colab

1. Acesse `https://the-internet.herokuapp.com/checkboxes` em uma célula do Colab.
2. Identifique qual checkbox já vem marcado com `.is_selected()`.
3. Inverta o estado de seleção de ambos os checkboxes clicando neles.

---

[← Módulo Anterior](../03-localizacao-de-elementos/README.md) | [Ir para o Módulo 05 →](../05-gerenciamento-de-esperas-waits/README.md)
