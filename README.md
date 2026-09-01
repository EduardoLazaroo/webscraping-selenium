# 🐍 Curso Completo de Web Scraping com Python e Selenium 4

Seja bem-vindo ao **Guia Definitivo e Didático de Web Scraping com Python e Selenium**! Este material foi especialmente desenvolvido para estudantes, desenvolvedores e pesquisadores que desejam dominar a automação web e a extração de dados de forma profissional, segura e eficiente.

---

## 🗺️ Sumário do Curso

O curso está dividido em 9 módulos progressivos em arquivos Markdown (`.md`). Você pode navegar diretamente para o tópico desejado utilizando os links abaixo:

1. [Módulo 01 - Introdução e Configuração de Ambiente](./01-introducao-e-configuracao/README.md)
   - O que é Web Scraping?
   - Instalação do Python, criação de `venv` e instalação do Selenium 4.
   - Entendendo o Selenium Manager (drivers automáticos).
   - O primeiro script Python "Hello World" com Selenium.

2. [Módulo 02 - Fundamentos de Navegação Web](./02-fundamentos-navegacao/README.md)
   - Inicialização e controle da janela do navegador.
   - Navegação: abrir URLs, voltar, avançar e recarregar páginas.
   - Inspeção de metadados (Título, URL atual, Código Fonte).
   - Screenshots e encerramento seguro de sessão (`close` vs `quit`).

3. [Módulo 03 - Localização de Elementos no DOM](./03-localizacao-de-elementos/README.md)
   - A classe `By` do Selenium.
   - `find_element` vs `find_elements`.
   - Estratégias de busca: `ID`, `CLASS_NAME`, `NAME`, `TAG_NAME`, `LINK_TEXT`.
   - **Guia Completo de XPATH**: caminhos relativos, seletores flexíveis e eixos.
   - **Guia Completo de CSS Selectors**.

4. [Módulo 04 - Interações com Elementos e Formulários](./04-interacoes-e-formularios/README.md)
   - Cliques, digitação (`send_keys`) e limpeza de campos (`clear`).
   - Manipulação avançada de Dropdowns (`Select`).
   - Verificação de estado (`is_selected`, `is_enabled`, `is_displayed`).
   - Ações compostas e gestos de mouse com `ActionChains` (Hover, Drag and Drop, Duplo clique).

5. [Módulo 05 - Gerenciamento de Esperas (Waits)](./05-gerenciamento-de-esperas-waits/README.md)
   - Por que páginas dinâmicas (AJAX/React/Vue) quebram scripts simples.
   - Por que NUNCA usar `time.sleep()`.
   - Esperas Implícitas (`implicitly_wait`).
   - Esperas Explícitas (`WebDriverWait`) e `expected_conditions`.

6. [Módulo 06 - Janelas, iFrames e Alertas JavaScript](./06-janelas-frames-e-alertas/README.md)
   - Como navegar e extrair dados dentro de iFrames.
   - Manipulação de múltiplas abas e janelas (`window_handles`).
   - Interceptando e respondendo a Alertas JavaScript (`Alert`).

7. [Módulo 07 - Execução de JavaScript e Scroll Dinâmico](./07-execucao-javascript-e-scroll/README.md)
   - Injeção de scripts no navegador com `execute_script()`.
   - Técnicas de Scroll: Scroll até o final, Scroll até elemento e Scroll infinito.
   - Leitura de propriedades DOM indisponíveis via Selenium tradicional.

8. [Módulo 08 - Recursos Avançados, Boas Práticas e Anti-Bot](./08-avancado-boas-praticas-anti-bot/README.md)
   - Configurações de inicialização (`ChromeOptions`): modo Headless, Incógnito, desativar imagens.
   - Modificando User-Agent e contornando detecções simples de automação.
   - Tratamento de exceções comuns no Selenium.
   - Boas práticas de arquitetura e exportação de dados (CSV e JSON).

9. [Módulo 09 - Projeto Prático Completo End-to-End](./09-projeto-pratico-completo/README.md)
   - Construção de um Web Scraper completo do zero.
   - Automação de busca, paginação, extração dinâmica de múltiplos dados.
   - Tratamento de dados ausentes e salvamento estruturado dos resultados.

---

## 🛠️ Pré-requisitos para os Alunos

- **Python 3.8+** instalado na máquina.
- **Navegador Google Chrome** instalado (versão recente).
- **Editor de Código** recomendados: VS Code, PyCharm ou Antigravity.
- Conhecimentos básicos de lógica de programação em Python (variáveis, loops e funções).
- Nocões básicas de HTML/CSS (tags, atributos e classes).

---

## 💡 Como Usar Este Material em Aula ou Estudo Autônomo

1. Clone ou baixe este repositório no seu computador:
   ```bash
   git clone <URL_DO_SEU_REPOSITORIO>
   cd webS
   ```
2. Siga os módulos na ordem cronológica recomendada.
3. Leia as explicações conceituais antes de executar o código.
4. Execute os exemplos de código em seu próprio ambiente e experimente alterar valores para fixar o aprendizado!

Aproveite o curso e bons estudos! 🚀
