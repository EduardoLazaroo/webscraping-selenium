# Módulo 05: Gerenciamento de Esperas (Implicit vs Explicit Waits)

Um dos maiores desafios no Web Scraping e na automação web é lidar com a velocidade de carregamento dos sites. Páginas modernas construídas com React, Vue, Angular ou requisições AJAX carregam dados de forma assíncrona. Se o Selenium tentar interagir com um elemento antes dele carregar, seu script falhará com exceções como `NoSuchElementException` ou `ElementClickInterceptedException`.

Neste módulo, você aprenderá por que **nunca deve usar `time.sleep()`** e como dominar as **Esperas Implícitas** e **Esperas Explícitas** com o `WebDriverWait`.

---

## 🛑 1. O Problema do `time.sleep()`

O comando `time.sleep(5)` do Python faz o seu programa parar rigidamente por 5 segundos, independentemente de a página carregar em 200 milissegundos ou em 10 segundos.

- **Se o site carregar em 0.5s**: Você desperdiçou 4.5s à toa (em mil requisições, isso significa horas desperdiçadas).
- **Se o site demorar 5.1s**: O seu script quebrará com erro do mesmo jeito!

---

## ⏳ 2. Espera Implícita (`implicitly_wait`)

A **Espera Implícita** instrui o Selenium a poll/sondar o DOM por um determinado período de tempo global ao tentar localizar qualquer elemento antes de lançar uma exceção.

```python
# Define um tempo máximo de espera de 10 segundos globalmente
driver.implicitly_wait(10)
```

### Como Funciona:
Se você tentar encontrar um elemento e ele já estiver na tela, a execução continua **imediatamente** (em milissegundos). Se não estiver, o Selenium tentará repetidamente até o limite de 10 segundos.

### ⚠️ Limitação da Espera Implícita:
Ela só espera o elemento estar **presente no HTML (DOM)**. Ela NÃO garante que o elemento esteja **visível**, **habilitado** ou **clicável** (por exemplo, o elemento pode estar escondido atrás de um modal de carregamento).

---

## 🎯 3. Espera Explícita (`WebDriverWait` + `expected_conditions`)

A **Espera Explícita** é a **boa prática padrão da indústria**. Ela permite definir uma condição específica (como *"aguarde até o botão ser clicável"* ou *"aguarde até o spinner sumir"*) para um elemento específico com um tempo limite máximo.

### Módulos Obrigatórios:
```python
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
```

### Sintaxe Básica:
```python
# Aguarda até 10 segundos para que o botão fique clicável
botao = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "btn-confirmar"))
)
botao.click()
```

---

## 📑 4. Principais Condições Esperadas (`expected_conditions`)

| Condição (`EC`) | Descrição |
|---|---|
| `presence_of_element_located((By, "valor"))` | Garante que o elemento exista na estrutura DOM do HTML. |
| `visibility_of_element_located((By, "valor"))` | Garante que o elemento exista E esteja visível na tela (largura/altura > 0). |
| `element_to_be_clickable((By, "valor"))` | Garante que o elemento esteja visível E habilitado para receber cliques. |
| `invisibility_of_element_located((By, "valor"))` | Aguarda até que um elemento (ex: ícone de carregamento/spinner) desapareça da tela. |
| `text_to_be_present_in_element((By, "valor"), "texto")` | Aguarda até que um determinado texto apareça dentro do elemento. |
| `title_contains("Palavra")` | Aguarda até que o título da aba contenha a palavra especificada. |

---

## 🧪 5. Script Completo Demonstrativo

Crie um arquivo chamado `05_gerenciamento_esperas.py` para testar os tipos de esperas em um site dinâmico real.

```python
# ==============================================================================
# SCRIPT: 05_gerenciamento_esperas.py
# OBJETIVO: Demonstrar o uso profissional de WebDriverWait e Expected Conditions.
# SITE ALVO: https://the-internet.herokuapp.com/dynamic_loading/1
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def testar_esperas_explicitas():
    print("🚀 Inicializando o navegador...")
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        url = "https://the-internet.herokuapp.com/dynamic_loading/1"
        print(f"🌐 Acessando site dinâmico: {url}")
        driver.get(url)

        # ----------------------------------------------------------------------
        # 1. Localizando o botão 'Start' que dispara o carregamento assíncrono
        # ----------------------------------------------------------------------
        # Usamos WebDriverWait para garantir que o botão 'Start' está pronto para clique
        wait = WebDriverWait(driver, 15) # Objeto de espera configurado para até 15 segundos
        
        botao_start = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//div[@id='start']/button"))
        )
        print("🔘 Clicando no botão 'Start' para iniciar a requisição AJAX...")
        botao_start.click()

        # ----------------------------------------------------------------------
        # 2. Aguardando o ícone de carregamento (Spinner) desaparecer da tela
        # ----------------------------------------------------------------------
        print("⏳ Aguardando a barra de carregamento (loading spinner) sumir...")
        wait.until(
            EC.invisibility_of_element_located((By.ID, "loading"))
        )
        print("✅ Carregamento concluído!")

        # ----------------------------------------------------------------------
        # 3. Aguardando o elemento de texto final ficar visível na tela
        # ----------------------------------------------------------------------
        print("🔍 Aguardando a mensagem oculta 'Hello World!' ficar visível...")
        texto_resultado = wait.until(
            EC.visibility_of_element_located((By.XPATH, "//div[@id='finish']/h4"))
        )

        print(f"🎉 Texto capturado com sucesso: '{texto_resultado.text}'")

    except Exception as e:
        print(f"❌ Erro de Timeout ou falha na espera: {e}")

    finally:
        print("\n🛑 Encerra o driver...")
        driver.quit()

if __name__ == "__main__":
    testar_esperas_explicitas()
```

---

## 💡 Tabela Comparativa Resumida

| Recurso | `time.sleep()` | `implicitly_wait` | `WebDriverWait` (Explícita) |
|---|---|---|---|
| **Eficiência** | Péssima | Média | **Excelente (Máxima)** |
| **Escopo** | Ponto fixo único | Global para a sessão | Específica por elemento e condição |
| **Trata Visibilidade?** | Não | Não | **Sim** |
| **Trata Clique?** | Não | Não | **Sim** |
| **Recomendado para Prod?**| **NUNCA** | Apenas scripts simples | **SEMPRE (Padrão Profissional)** |

---

## 📌 Exercício Proposto

1. Acesse o site `https://the-internet.herokuapp.com/dynamic_controls`.
2. Clique no botão "Remove" (que remove um checkbox da tela).
3. Use o `WebDriverWait` e `EC.invisibility_of_element_located` para esperar o checkbox desaparecer.
4. Em seguida, use `EC.text_to_be_present_in_element` para confirmar que a mensagem "It's gone!" foi exibida.

---

[← Módulo Anterior](../04-interacoes-e-formularios/README.md) | [Ir para o Módulo 06 →](../06-janelas-frames-e-alertas/README.md)
