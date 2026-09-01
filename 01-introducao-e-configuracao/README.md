# Módulo 01: Introdução ao Web Scraping e Configuração do Ambiente

neste módulo inicial, você aprenderá o que é Web Scraping, entendará as diferenças entre Scraping e Crawling, configurará o ambiente virtual Python do zero e escreverá seu primeiro script automatizado utilizando o **Selenium 4**.

---

## 🎯 1. O que é Web Scraping?

**Web Scraping** (ou raspagem de dados da web) é o processo automatizado de extrair dados e informações de sites. Em vez de copiar e colar manualmente informações de centenas de páginas, escrevemos um programa em Python para acessar o site, navegar pelas telas, ler o conteúdo desejado e salvar esses dados em um formato estruturado (como CSV, JSON ou Banco de Dados).

### 💬 Scraping vs Crawling: Qual a diferença?
- **Web Crawling**: Trata-se do processo de navegar sistematicamente pela web descobrindo novas páginas e indexando links (como faz o motor de busca do Google).
- **Web Scraping**: Trata-se da extração focada de dados específicos de páginas conhecidas (ex: extrair o preço de 500 produtos em um e-commerce).

---

## ⚠️ 2. Ética e Boas Práticas no Web Scraping

Antes de iniciar qualquer coleta automatizada, lembre-se de:
1. **Respeitar os Termos de Serviço** do site alvo.
2. **Verificar o arquivo `robots.txt`** do site (exemplo: `https://exemplo.com/robots.txt`).
3. **Evitar sobrecarregar os servidores**: Adicione pausas adequadas entre as requisições para não causar negação de serviço (DDoS não intencional).
4. **Não coletar dados sensíveis ou pessoais** desrespeitando leis de privacidade (como LGPD ou GDPR).

---

## 💻 3. Configurando o Ambiente Virtual em Python

Um **Ambiente Virtual** (`venv`) é uma pasta isolada onde instalaremos as bibliotecas do nosso projeto sem afetar outros projetos Python do sistema.

### Passo 1: Abrir o Terminal / Prompt de Comando
Abra o seu terminal na pasta raiz do seu projeto (`webS`).

### Passo 2: Criar o Ambiente Virtual
Execute o comando correspondente ao seu sistema operacional:

**No Windows (PowerShell ou Prompt de Comando):**
```bash
python -m venv venv
```

**No Linux ou macOS:**
```bash
python3 -m venv venv
```

### Passo 3: Ativar o Ambiente Virtual

**No Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```
*(Se receber erro de permissão no PowerShell, execute primeiro `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`)*

**No Windows (Prompt de Comando - CMD):**
```cmd
.\venv\Scripts\activate.bat
```

**No Linux ou macOS:**
```bash
source venv/bin/activate
```

Quando o ambiente virtual for ativado com sucesso, você verá o prefixo `(venv)` no início da linha de comando do seu terminal.

---

## 📦 4. Instalando o Selenium 4

Com o ambiente `(venv)` ativo, instale a biblioteca do Selenium:

```bash
pip install selenium
```

### 🚀 A Grande Novidade do Selenium 4: Selenium Manager!
Nas versões antigas do Selenium (Selenium 3), era obrigatório baixar manualmente um arquivo executável chamado `chromedriver.exe` compatível exatamente com a versão do seu Google Chrome e colocá-lo no `PATH` do sistema.

No **Selenium 4**, o recurso chamado **Selenium Manager** faz o download e o gerenciamento automático do driver adequado em tempo de execução! Você não precisa mais se preocupar em baixar ou atualizar o `chromedriver` manualmente.

---

## 🧪 5. Seu Primeiro Script: "Hello World" com Selenium 4

Crie um arquivo chamado `01_hello_selenium.py` para testar sua instalação.

### Código Python Comentado:

```python
# ==============================================================================
# SCRIPT: 01_hello_selenium.py
# OBJETIVO: Verificar a instalação do Selenium 4 e abrir o navegador Chrome.
# ==============================================================================

# Importamos o módulo webdriver do selenium, que gerencia os navegadores.
from selenium import webdriver
import time

def main():
    print("🚀 Iniciando o navegador Google Chrome...")
    
    # Inicializa a instância do driver do Chrome.
    # Graças ao Selenium 4, o driver é baixado e configurado automaticamente!
    driver = webdriver.Chrome()
    
    try:
        # Define a URL que desejamos acessar
        url_alvo = "https://www.python.org"
        print(f"🌐 Navegando para: {url_alvo}")
        
        # O método .get() instrui o navegador a carregar a página especificada
        driver.get(url_alvo)
        
        # Obtém o título da página carregada no navegador
        titulo_pagina = driver.title
        print(f"✅ Página carregada com sucesso!")
        print(f"📌 Título da página: '{titulo_pagina}'")
        
        # Pausa temporária de 3 segundos apenas para podermos visualizar o navegador aberto
        time.sleep(3)
        
    except Exception as erro:
        print(f"❌ Ocorreu um erro durante a execução: {erro}")
        
    finally:
        # O bloco 'finally' garante que o navegador será fechado mesmo se ocorrer erro.
        print("🛑 Fechando o navegador...")
        driver.quit()
        print("🎉 Execução concluída!")

# Ponto de entrada padrão em scripts Python
if __name__ == "__main__":
    main()
```

---

## 🔍 Explicação Detalhada do Código

- **`from selenium import webdriver`**: Importa a ferramenta principal do Selenium responsável pelo controle direto do navegador web.
- **`driver = webdriver.Chrome()`**: Cria o objeto de automação. Ao executar esta linha, uma janela real do Google Chrome será aberta na sua tela controlada pelo código.
- **`driver.get("https://www.python.org")`**: Envia o comando HTTP GET para carregar o site informado. O código aguarda o evento de carregamento base do DOM da página ser concluído.
- **`driver.title`**: Atributo de leitura que retorna o texto que aparece na aba do navegador (a tag `<title>` do HTML).
- **`driver.quit()`**: Fecha **todas** as janelas do navegador abertas pelo script e encerra o processo de fundo do driver de forma limpa.

---

## 📌 Exercício Proposto para os Alunos

1. Altere o script acima para acessar outro site da sua escolha (ex: `https://www.wikipedia.org`).
2. Imprima no terminal o título do site acessado.
3. Garanta que o navegador feche corretamente após 5 segundos.

---

[← Voltar ao Sumário Principal](../README.md) | [Ir para o Módulo 02 →](../02-fundamentos-navegacao/README.md)
