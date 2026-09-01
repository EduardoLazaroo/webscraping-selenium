# Módulo 02: Fundamentos de Navegação e Inspeção no Google Colab

Neste módulo, aprenderemos os comandos essenciais para controlar o navegador, realizar navegação entre páginas, extrair dados do cabeçalho da aplicação, manipular a resolução virtual e inspecionar capturas de tela (screenshots) diretamente no **Google Colab**.

---

## 🎯 1. Principais Comandos de Navegação

O objeto `driver` possui métodos para simular o comportamento de um usuário navegando pela web:

| Método | Descrição |
|---|---|
| `driver.get(url)` | Carrega a página da URL especificada. |
| `driver.back()` | Simula o clique no botão "Voltar" do navegador. |
| `driver.forward()` | Simula o clique no botão "Avançar" do navegador. |
| `driver.refresh()` | Recarrega/atualiza a página atual (`F5`). |

---

## 📐 2. Dimensionamento da Resolução Virtual no Colab

Como o Google Colab roda em modo **Headless (sem monitor físico)**, a resolução do navegador é definida virtualmente:

| Método | Descrição |
|---|---|
| `driver.set_window_size(1920, 1080)` | Define a resolução de Desktop Full HD (recomendada para scraping). |
| `driver.set_window_size(375, 812)` | Simula a resolução de uma tela de smartphone (visão Mobile). |

---

## 📄 3. Extração de Metadados da Página

Durante a execução do scraper, é essencial validar se o navegador alcançou a rota correta:

- `driver.title`: Retorna o título da página HTML (tag `<title>`).
- `driver.current_url`: Retorna a URL exata em que o navegador se encontra (útil após redirecionamentos).
- `driver.page_source`: Retorna todo o código HTML puro da página como uma string Python.

---

## 📸 4. Screenshots e Exibição no Google Colab

Como não vemos o navegador abrindo no Colab, o método `save_screenshot` combinado com `IPython.display` é a ferramenta visual oficial para inspecionar páginas raspadas:

```python
from IPython.display import Image, display

# Salva a captura de tela no disco
driver.save_screenshot("captura.png")

# Exibe a imagem dentro do próprio notebook do Colab
display(Image("captura.png"))
```

---

## 🧪 5. Script Completo de Demonstração (`02_navegacao_basica.py`)

```python
# ==============================================================================
# SCRIPT: 02_navegacao_basica.py
# OBJETIVO: Navegação, metadados e screenshots no Google Colab.
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

try:
    from IPython.display import Image, display
except ImportError:
    Image, display = None, None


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


def testar_navegacao():
    print("🚀 Inicializando o Google Chrome no Colab...")
    driver = criar_driver()

    try:
        # 1. Navegar para o primeiro site (Wikipedia)
        url_1 = "https://www.wikipedia.org"
        print(f"\n🌐 Navegando para: {url_1}")
        driver.get(url_1)
        
        print(f"📌 Título 1: {driver.title}")
        print(f"🔗 URL Atual 1: {driver.current_url}")

        time.sleep(1)

        # 2. Navegar para o segundo site (Python.org)
        url_2 = "https://www.python.org"
        print(f"\n🌐 Navegando para: {url_2}")
        driver.get(url_2)

        print(f"📌 Título 2: {driver.title}")
        print(f"🔗 URL Atual 2: {driver.current_url}")

        time.sleep(1)

        # 3. Voltar para a página anterior (Wikipedia)
        print("\n⬅️ Simulando o botão 'Voltar' do navegador...")
        driver.back()
        print(f"📌 Título após voltar: {driver.title}")

        time.sleep(1)

        # 4. Avançar novamente para o Python.org
        print("\n➡️ Simulando o botão 'Avançar' do navegador...")
        driver.forward()
        print(f"📌 Título após avançar: {driver.title}")

        # 5. Recarregar a página (F5)
        print("\n🔄 Recarregando a página (Refresh)...")
        driver.refresh()

        # 6. Redimensionar para mobile e tirar screenshot
        print("\n📱 Redimensionando resolução para mobile (375x812)...")
        driver.set_window_size(375, 812)
        
        nome_screenshot = "02_captura_python_mobile.png"
        driver.save_screenshot(nome_screenshot)
        print(f"📸 Screenshot salvo como '{nome_screenshot}'.")

        if display and Image:
            print("🖼️ Exibindo captura mobile no notebook:")
            display(Image(nome_screenshot))

        # 7. Tamanho do HTML retornado
        html_puro = driver.page_source
        print(f"📄 Tamanho do HTML recebido: {len(html_puro)} caracteres.")

    except Exception as e:
        print(f"❌ Erro ocorrido: {e}")

    finally:
        print("\n🛑 Encerrando sessão do driver no Colab...")
        driver.quit()


if __name__ == "__main__":
    testar_navegacao()
```

---

## ⚡ 6. Diferença Crucial: `driver.close()` vs `driver.quit()`

- **`driver.close()`**: Fecha a aba ativa atual.
- **`driver.quit()`**: Encerra todas as abas, desaloca o processo do ChromeDriver no servidor Linux do Colab e libera a memória RAM da máquina virtual. **Sempre utilize `driver.quit()` no bloco `finally`**.

---

## 📌 Exercícios Propostos no Colab

1. Crie uma célula no Colab que navegue até `https://www.google.com`, capture a URL atual, em seguida navegue para `https://www.bing.com` e tire um screenshot de cada um.
2. Altere o tamanho da resolução virtual para Full HD (`1920, 1080`) e confira a visualização inline no notebook.

---

[← Módulo Anterior](../01-introducao-e-configuracao/README.md) | [Ir para o Módulo 03 →](../03-localizacao-de-elementos/README.md)
