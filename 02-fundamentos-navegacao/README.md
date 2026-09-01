# Módulo 02: Fundamentos de Navegação e Inspeção com Selenium

Neste módulo, aprenderemos os comandos essenciais para controlar a janela do navegador, realizar navegação entre páginas, extrair dados do cabeçalho da aplicação e tirar capturas de tela (screenshots) automatizadas.

---

## 🎯 1. Principais Comandos de Navegação

O objeto `driver` possui métodos para simular o comportamento de um usuário interagindo com as setas e botões do navegador:

| Método | Descrição |
|---|---|
| `driver.get(url)` | Carrega a página da URL especificada. |
| `driver.back()` | Simula o clique no botão "Voltar" do navegador. |
| `driver.forward()` | Simula o clique no botão "Avançar" do navegador. |
| `driver.refresh()` | Recarrega/atualiza a página atual (`F5`). |

---

## 📐 2. Dimensionamento da Janela

Podemos alterar a resolução da janela para testar responsividade ou garantir que todos os elementos visíveis apareçam na tela:

| Método | Descrição |
|---|---|
| `driver.maximize_window()` | Maximiza a janela para ocupar toda a tela. |
| `driver.minimize_window()` | Minimiza a janela na barra de tarefas. |
| `driver.set_window_size(w, h)` | Define a largura (`w`) e altura (`h`) em pixels (ex: 1920, 1080). |

---

## 📄 3. Extração de Metadados da Página

Durante o scraping, é fundamental validar se estamos na página correta antes de tentar extrair elementos. Os três atributos mais importantes são:

- `driver.title`: Retorna o título da página HTML.
- `driver.current_url`: Retorna a URL exata em que o navegador se encontra (útil após redirecionamentos).
- `driver.page_source`: Retorna todo o código HTML puro da página como uma string.

---

## 📸 4. Screenshots: Tirando Fotos da Tela

Tirar capturas de tela é útil para relatórios, auditorias de scraping ou para registrar erros durante a automação.

```python
driver.save_screenshot("minha_captura.png")
```

---

## 🧪 5. Script Completo de Demonstração

Crie um arquivo chamado `02_navegacao_basica.py` e execute o código abaixo:

```python
# ==============================================================================
# SCRIPT: 02_navegacao_basica.py
# OBJETIVO: Demonstrar navegação, redimensionamento, leitura de metadados e screenshot.
# ==============================================================================

from selenium import webdriver
import time
import os

def testar_navegacao():
    print("🚀 Inicializando o Google Chrome...")
    driver = webdriver.Chrome()

    try:
        # 1. Maximizar a janela para garantir visualização completa
        driver.maximize_window()
        print("🖥️ Janela maximizada.")

        # 2. Navegar para o primeiro site (Wikipedia)
        url_1 = "https://www.wikipedia.org"
        print(f"\n🌐 Navegando para: {url_1}")
        driver.get(url_1)
        
        # Imprimir informações da página 1
        print(f"📌 Título 1: {driver.title}")
        print(f"🔗 URL Atual 1: {driver.current_url}")

        time.sleep(2) # Pausa apenas para observação didática

        # 3. Navegar para o segundo site (Python.org)
        url_2 = "https://www.python.org"
        print(f"\n🌐 Navegando para: {url_2}")
        driver.get(url_2)

        # Imprimir informações da página 2
        print(f"📌 Título 2: {driver.title}")
        print(f"🔗 URL Atual 2: {driver.current_url}")

        time.sleep(2)

        # 4. Voltar para a página anterior (Wikipedia)
        print("\n⬅️ Simulando o botão 'Voltar' do navegador...")
        driver.back()
        print(f"📌 Título após voltar: {driver.title}")
        print(f"🔗 URL após voltar: {driver.current_url}")

        time.sleep(2)

        # 5. Avançar novamente para o Python.org
        print("\n➡️ Simulando o botão 'Avançar' do navegador...")
        driver.forward()
        print(f"📌 Título após avançar: {driver.title}")

        # 6. Recarregar a página (F5)
        print("\n🔄 Recarregando a página (Refresh)...")
        driver.refresh()

        # 7. Redimensionar a janela para simular tela de celular (Mobile View)
        print("\n📱 Redimensionando janela para formato mobile (375x812)...")
        driver.set_window_size(375, 812)
        time.sleep(2)

        # 8. Capturar um Screenshot da página
        nome_screenshot = "captura_python_org.png"
        driver.save_screenshot(nome_screenshot)
        print(f"📸 Screenshot salvo como '{nome_screenshot}' no diretório atual.")

        # 9. Verificar o tamanho do código-fonte HTML extraído
        html_puro = driver.page_source
        print(f"📄 Tamanho total do HTML capturado: {len(html_puro)} caracteres.")

    except Exception as e:
        print(f"❌ Erro ocorrido: {e}")

    finally:
        # Encerra o driver completamente
        print("\n🛑 Encerra sessão do driver...")
        driver.quit()

if __name__ == "__main__":
    testar_navegacao()
```

---

## ⚡ 6. Diferença Crucial: `driver.close()` vs `driver.quit()`

Muitos alunos se confundem entre esses dois comandos:

1. **`driver.close()`**: Fecha a **aba/janela atual** que está focada pelo Selenium. Se houver outras abas abertas, o processo do driver continuará rodando na memória.
2. **`driver.quit()`**: Fecha **todas as abas, todas as janelas** e **finaliza o processo de fundo do ChromeDriver**. É a boa prática recomendada para colocar no bloco `finally` para evitar vazamento de memória na sua máquina.

---

## 📌 Exercícios Propostos

1. Crie um script que navegue até o `google.com`, imprima a URL atual, vá para o `bing.com`, tire uma foto de cada um e salve com nomes diferentes.
2. Defina a resolução da janela para Full HD (`1920x1080`) e verifique se o arquivo `.png` gerado salvou na resolução correta.

---

[← Módulo Anterior](../01-introducao-e-configuracao/README.md) | [Ir para o Módulo 03 →](../03-localizacao-de-elementos/README.md)
