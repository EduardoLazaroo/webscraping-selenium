# Módulo 04: Interações com Elementos, Formulários e Ações Avançadas

Após localizar um elemento HTML na página, o próximo passo é interagir com ele. Neste módulo, aprenderemos como digitar em campos de texto, enviar formulários, selecionar opções em dropdowns, marcar checkboxes e realizar ações de mouse com a classe `ActionChains`.

---

## 🎯 1. Métodos Básicos de Interação

No objeto `WebElement` retornado por `find_element()`, os três métodos mais comuns de interação são:

| Método | Descrição |
|---|---|
| `elemento.click()` | Simula o clique do mouse sobre o elemento. |
| `elemento.send_keys("texto")` | Digita o texto fornecido no campo de entrada. |
| `elemento.clear()` | Limpa todo o conteúdo de texto presente no campo de input. |

---

## ⌨️ 2. Enviando Teclas Especiais (`Keys`)

Para simular o pressionamento de teclas como `ENTER`, `TAB`, `ESCAPE` ou `BACKSPACE`, utilizamos o módulo `Keys`:

```python
from selenium.webdriver.common.keys import Keys

# Digita o termo de busca e pressiona a tecla ENTER
campo_busca.send_keys("Python Selenium" + Keys.ENTER)
```

---

## 📊 3. Manipulação de Dropdowns (`Select`)

Campos de seleção `<select>` exigem um tratamento especial no Selenium. Para isso, utilizamos a classe auxiliar `Select`:

```python
from selenium.webdriver.support.ui import Select

# 1. Localiza o elemento <select> no HTML
elemento_select = driver.find_element(By.ID, "pais-dropdown")

# 2. Cria o objeto Select do Selenium
select = Select(elemento_select)

# 3. Formas de selecionar uma opção:
select.select_by_visible_text("Brasil")  # Pelo texto exato visível na tela
select.select_by_value("BR")             # Pelo atributo 'value' do HTML (<option value="BR">)
select.select_by_index(2)                # Pela posição numérica (0-indexed)
```

---

## 🖱️ 4. Ações Avançadas de Mouse e Teclado (`ActionChains`)

A classe `ActionChains` permite encadear gestos de mouse e teclado mais complexos, tais como passar o mouse por cima de um menu (Hover), arrastar e soltar (Drag and Drop), dar duplo clique ou clicar com o botão direito.

```python
from selenium.webdriver import ActionChains

actions = ActionChains(driver)

# Passar o mouse sobre um elemento (Hover)
actions.move_to_element(menu_suspenso).perform()

# Duplo Clique
actions.double_click(elemento_texto).perform()

# Clique com Botão Direito (Context Click)
actions.context_click(elemento).perform()

# Arrastar e Soltar (Drag and Drop)
actions.drag_and_drop(origem, destino).perform()
```

> **IMPORTANTE**: Lembre-se de sempre chamar o método `.perform()` no final de uma cadeia de ações para que elas sejam efetivamente executadas no navegador!

---

## 🧪 5. Script Completo Demonstrativo

Crie um arquivo chamado `04_interacoes_formularios.py` para testar os conceitos em um formulário de demonstração web.

```python
# ==============================================================================
# SCRIPT: 04_interacoes_formularios.py
# OBJETIVO: Simular preenchimento de formulário, checkbox, dropdown e ActionChains.
# SITE ALVO: https://demoqa.com/automation-practice-form (ou equivalente de treino)
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver import ActionChains
import time

def testar_interacoes():
    print("🚀 Inicializando o navegador...")
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        # Acesse uma página interativa de testes
        url = "https://the-internet.herokuapp.com/inputs"
        print(f"🌐 Acessando página de inputs: {url}")
        driver.get(url)

        # ----------------------------------------------------------------------
        # 1. Digitando e limpando campos numéricos
        # ----------------------------------------------------------------------
        campo_numero = driver.find_element(By.TAG_NAME, "input")
        
        print("✍️ Digitando o número '12345'...")
        campo_numero.send_keys("12345")
        time.sleep(1)

        print("🧹 Limpando o campo...")
        campo_numero.clear()
        time.sleep(1)

        print("✍️ Digitando o número '98765'...")
        campo_numero.send_keys("98765")
        time.sleep(2)

        # ----------------------------------------------------------------------
        # 2. Testando Dropdowns (<select>)
        # ----------------------------------------------------------------------
        url_dropdown = "https://the-internet.herokuapp.com/dropdown"
        print(f"\n🌐 Acessando página de Dropdown: {url_dropdown}")
        driver.get(url_dropdown)

        elemento_select = driver.find_element(By.ID, "dropdown")
        select = Select(elemento_select)

        # Listar todas as opções disponíveis
        todas_opcoes = select.options
        print(f"📌 Total de opções no Dropdown: {len(todas_opcoes)}")
        for op in todas_opcoes:
            print(f"   -> Opção: '{op.text}' | Valor: '{op.get_attribute('value')}'")

        print("👉 Selecionando 'Option 2' pelo texto visível...")
        select.select_by_visible_text("Option 2")
        time.sleep(2)

        print("👉 Selecionando 'Option 1' pelo índice...")
        select.select_by_index(1)
        time.sleep(2)

        # ----------------------------------------------------------------------
        # 3. Testando Hover (Mouseover) com ActionChains
        # ----------------------------------------------------------------------
        url_hovers = "https://the-internet.herokuapp.com/hovers"
        print(f"\n🌐 Acessando página de Hovers: {url_hovers}")
        driver.get(url_hovers)

        # Encontra o avatar da primeira pessoa
        avatar_1 = driver.find_element(By.XPATH, "(//div[@class='figure'])[1]")

        # Instancia ActionChains e passa o mouse por cima
        actions = ActionChains(driver)
        print("🖱️ Passando o mouse (hover) sobre a primeira imagem de perfil...")
        actions.move_to_element(avatar_1).perform()
        time.sleep(2)

        # Verifica se a legenda ficou visível após o hover
        legenda = driver.find_element(By.XPATH, "(//div[@class='figcaption']/h5)[1]")
        print(f"✅ Texto da legenda que apareceu no hover: '{legenda.text}'")

    except Exception as e:
        print(f"❌ Erro durante as interações: {e}")

    finally:
        print("\n🛑 Fechando o navegador...")
        driver.quit()

if __name__ == "__main__":
    testar_interacoes()
```

---

## 🔍 Verificando os Estados dos Elementos (`is_*`)

Antes de clicar ou digitar em um elemento, é boa prática verificar seu estado para evitar erros:

- `elemento.is_displayed()`: Retorna `True` se o elemento estiver visível na tela e `False` se estiver escondido via CSS (`display: none` ou `visibility: hidden`).
- `elemento.is_enabled()`: Retorna `True` se o botão ou input estiver ativo e interagível (não desabilitado via HTML `disabled`).
- `elemento.is_selected()`: Retorna `True` se o Checkbox ou Radio Button estiver marcado.

---

## 📌 Exercícios Propostos

1. Escreva um script para acessar a página `https://the-internet.herokuapp.com/checkboxes`.
2. Verifique qual dos dois checkboxes já vem marcado por padrão usando `.is_selected()`.
3. Inverta o estado dos checkboxes (desmarque o marcado e marque o desmarcado).

---

[← Módulo Anterior](../03-localizacao-de-elementos/README.md) | [Ir para o Módulo 05 →](../05-gerenciamento-de-esperas-waits/README.md)
