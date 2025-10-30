# 🚀 Formação OpenAI e Python - Projeto Chatbots e Ferramentas de IA

Bem-vindo(a) ao meu repositório da formação "OpenAI e Python: crie ferramentas poderosas e chatbots inteligentes com as APIs da OpenAI" da Alura! Este espaço documenta a construção de diversos assistentes e ferramentas de IA, incluindo um chatbot de e-commerce e automatizadores de testes, desenvolvidos ao longo dos 5 cursos da formação.

O foco aqui é a aplicação prática das APIs da OpenAI, incluindo a API de Assistentes (Code Interpreter, Function Calling e File Search), Fine-Tuning de modelos, Embeddings com Faiss e a criação de aplicações web com Flask, para criar soluções inteligentes e automatizar tarefas complexas.

## 📂 Estrutura do Projeto

Este repositório está organizado nas seguintes pastas principais, cada uma correspondendo a um módulo da formação:

1.  **`1.GPT_Python_criando_ferramentas_com_API`**: Contém os scripts do primeiro curso, focados na conexão com a API da OpenAI. Aborda a criação de ferramentas práticas como categorizador de produtos, analisador de sentimentos, detector de fraudes em transações e o cálculo de tokens/custos.

2.  **`2.Python_GPT_crie_seu_chatbot_com_IA`**: Focado na construção de um chatbot de e-commerce (EcoMart) usando Flask. Implementa a API de Assistentes (beta), gerenciamento de histórico de conversa (Threads), seleção de personas baseada em sentimento, uso de Function Calling e a integração com a API Vision para análise de imagens enviadas pelo usuário.

3.  **`3.GPT_Code_Interpreter_Python_crie_assistentes_aumente_sua_produtividade`**: Utiliza a ferramenta Code Interpreter para criar assistentes de produtividade para desenvolvedores. O projeto analisa uma aplicação de análise de dados (Twitch) para gerar automaticamente mensagens de commit, documentação de código (Docstrings PEP 257), revisões de código (PEP 8) e testes unitários com Pytest.

4.  **`4.OpenAI_Python_otimize_desenvolvimento_de_testes_com_IA`**: Focado na automação completa do fluxo de testes E2E (End-to-End) para uma aplicação web (AcordeLab) usando Selenium. O projeto cria um pipeline que gera Casos de Uso, Cenários de Teste e scripts de teste funcionais a partir de um único prompt. Aborda técnicas avançadas como Fine-Tuning de modelos, JSON Mode para geração de dados de teste e busca vetorial com Embeddings (Faiss) para seleção de arquivos de contexto (RAG).

5.  **`5.OpenAI_avalie_otimize_seu_código_com_Code_Interpreter`**: Aborda a análise de algoritmos complexos (Notação Big O) em um projeto de alocação de tarefas (DevOps). Implementa uma orquestração de ferramentas (Function Calling) onde um assistente principal delega tarefas para sub-assistentes especialistas em complexidade de tempo, complexidade de memória e conformidade com PEP 8.

## 🛠️ Tecnologias Utilizadas

Nesta formação, as principais tecnologias e ferramentas utilizadas para construir os assistentes de IA e as aplicações de back-end foram:

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-43B02A?style=for-the-badge&logo=selenium&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)

* **Python:** Linguagem principal para toda a lógica de back-end, scripts de automação e interação com as APIs.
* **OpenAI API:** Utilização central dos modelos GPT-4, GPT-4o e GPT-3.5-Turbo para geração de texto, análise de código, visão computacional e muito mais.
* **OpenAI Assistants API:** Ferramenta principal para criar assistentes autônomos, utilizando:
    * **Code Interpreter:** Para avaliar, revisar e gerar códigos Python, como no Curso 3 e 5.
    * **Function Calling:** Para orquestrar ferramentas e executar funções Python personalizadas, como no Curso 2 e 5.
    * **File Search (Retrieval):** Para permitir que a IA consulte arquivos de contexto (HTML, CSS, JS, .txt) para formular respostas, como no Curso 2, 4 e 5.
* **OpenAI Fine-Tuning:** Técnica de refinamento de modelo (GPT-3.5-Turbo) aplicada no Curso 4 para gerar Casos de Uso com formato específico.
* **Embeddings & Faiss:** Geração de vetores de texto (Embeddings) e criação de um banco de dados vetorial com Faiss para busca semântica (RAG) no Curso 4.
* **Flask:** Framework web leve usado no Curso 2 para construir a interface de front-end e os endpoints do chatbot.
* **Selenium:** Ferramenta de automação de navegador usada no Curso 4 para executar os testes E2E (End-to-End) gerados pela IA.
* **Pytest:** Framework utilizado no Curso 3 como base para a geração de testes unitários pela IA.
* **Pandas & Matplotlib:** Bibliotecas de análise e visualização de dados usadas nos Cursos 3 e 5 para manipular arquivos CSV e gerar gráficos.
* **Tiktoken:** Biblioteca usada no Curso 1 para contagem precisa de tokens e estimativa de custos da API.

## ☕ Como Usar/Executar o Projeto

Esta formação é composta por 5 projetos independentes, cada um em sua respectiva pasta. A maioria dos scripts pode ser executada diretamente no terminal, mas os Cursos 2 e 5 envolvem aplicações web (Flask) que rodam como um servidor.

### 1. Configuração Inicial (Obrigatória)

Antes de executar qualquer aplicação, você precisa configurar seu ambiente:

1.  **Clone o Repositório:** (Use a URL do seu repositório GitHub)
    ```bash
    git clone https://github.com/Niclevicz/Formacao-OpenAI-Python-Alura.git
    cd Formacao-OpenAI-Python-Alura
    ```

2.  **Crie e Ative um Ambiente Virtual:**
    É uma boa prática criar um ambiente virtual (venv) para isolar as dependências de todos os projetos.
    ```bash
    # Criar o ambiente
    python -m venv venv
    
    # Ativar no Windows
    .\venv\Scripts\activate
    
    # Ativar no macOS/Linux
    source venv/bin/activate
    ```

3.  **Instale as Dependências (Por Curso):**
    Cada curso (pasta `1.GPT_Python...`, `2.Python_GPT...`, etc.) possui seu próprio arquivo `requirements.txt`. Você deve instalar as dependências **antes** de rodar cada projeto.

    **Exemplo para o Curso 1:**
    ```bash
    cd 1.GPT_Python_criando_ferramentas_com_API
    pip install -r requirements.txt
    cd ..
    ```
    (Repita o processo de `cd` e `pip install -r requirements.txt` para as pastas dos Cursos 2, 3, 4 e 5)

4.  **Configure as Chaves de API (.env):**
    Todos os 5 projetos precisam de um arquivo `.env` na sua respectiva pasta para funcionar. O arquivo `.gitignore` principal já está configurado para proteger esses arquivos.

    **Para cada uma das 5 pastas de curso**, crie um arquivo chamado `.env` e adicione sua chave:
    ```
    OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxx
    ```
    *(Observação: O Curso 5 também precisa da sua `GEMINI_API_KEY` dentro do arquivo .env dele)*

---
### 2. Executando os Cursos 1, 3 e 4 (Scripts de Console)

Estes projetos (Ferramentas, Code Interpreter e Otimização de Testes) são compostos por scripts que rodam diretamente no terminal.

1.  Garanta que as **dependências** da pasta do curso foram instaladas (Passo 3 da Configuração Inicial).
2.  Navegue até a pasta do curso desejado (ex: `cd 3.GPT_Code_Interpreter...`).
3.  Execute o script principal (`main.py`) ou o script específico da aula:
    ```bash
    # Exemplo para o Curso 1 (rodando o categorizador)
    python categorizador.py
    
    # Exemplo para o Curso 3 (rodando o main)
    python main.py
    
    # Exemplo para o Curso 4 (rodando o main)
    python main.py
    ```

---
### 3. Executando o Curso 2 (Chatbot EcoMart - Flask)

Este projeto é uma aplicação web Flask que roda um chatbot.

1.  Garanta que as **dependências** da pasta `2.Python_GPT_crie_seu_chatbot_com_IA` foram instaladas.
2.  Navegue até a pasta do curso:
    ```bash
    cd 2.Python_GPT_crie_seu_chatbot_com_IA
    ```
3.  Execute o script principal do Flask (o `app.py`):
    ```bash
    python app.py
    ```
4.  **Acesse o Chatbot:**
    Abra seu navegador e acesse [http://127.0.0.1:5000](http://127.0.0.1:5000).

---
### 4. Executando o Curso 5 (Análise de Algoritmos - Flask API + Cliente)

Este projeto é dividido em dois: uma API Flask que simula o servidor e um cliente que a consome. Eles devem rodar em **dois terminais separados simultaneamente**.

**Terminal 1 (Servidor API):**
1.  Garanta que as **dependências** da pasta `5.OpenAI_avalie_otimize_seu_código_com_Code_Interpreter` foram instaladas.
2.  Navegue até a pasta do curso:
    ```bash
    cd 5.OpenAI_avalie_otimize_seu_código_com_Code_Interpreter
    ```
3.  Inicie a API de simulação de tarefas:
    ```bash
    python api_simulacao_tarefas.py
    ```
    (Mantenha este terminal rodando. Ele estará servindo na porta 5000)

**Terminal 2 (Cliente de Análise):**
1.  Abra um **novo** terminal.
2.  Ative o mesmo ambiente virtual (`.\venv\Scripts\activate` ou `source venv/bin/activate`).
3.  Navegue até a mesma pasta do curso:
    ```bash
    cd 5.OpenAI_avalie_otimize_seu_código_com_Code_Interpreter
    ```
4.  Execute o script de chat (`ia_chat.py`) que irá interagir com os assistentes e consumir a API do Terminal 1:
    ```bash
    python ia_chat.py
    ```

## 📖 Conteúdo Detalhado

Abaixo, um detalhamento do conteúdo abordado em cada parte da formação, com links para as respectivas pastas:

1.  **[GPT e Python: criando ferramentas com a API](./1.GPT_Python_criando_ferramentas_com_API/)**:
    * Fundamentos da API da OpenAI (GPT-3.5 e GPT-4).
    * Criação de ferramentas práticas: categorizador de produtos, analisador de sentimentos e detector de fraudes em transações.
    * Contagem de tokens com `Tiktoken` e seleção dinâmica de modelos para otimização de custos.

2.  **[Python e GPT: crie seu chatbot com IA](./2.Python_GPT_crie_seu_chatbot_com_IA/)**:
    * Construção de um chatbot de e-commerce (EcoMart) com back-end em Flask.
    * Implementação da API de Assistentes (beta) e gerenciamento de histórico de conversa (Threads).
    * Seleção dinâmica de personas (compassiva, pragmática, entusiasta) baseada na análise de sentimento do usuário.
    * Integração da API Vision para permitir que o chatbot analise imagens (ex: produtos com defeito) enviadas pelo usuário.

3.  **[GPT Code Interpreter e Python: crie assistentes e aumente sua produtividade](./3.GPT_Code_Interpreter_Python_crie_assistentes_aumente_sua_produtividade/)**:
    * Uso da ferramenta Code Interpreter para criar assistentes de produtividade para desenvolvedores (DevTools).
    * Criação de um assistente que analisa um projeto de análise de dados da Twitch.
    * Geração automática de mensagens de commit (padrão Git), documentação (Docstrings PEP 257), revisões de código (PEP 8) e testes unitários (Pytest).

4.  **[OpenAI e Python: otimize o desenvolvimento de testes com IA](./4.OpenAI_Python_otimize_desenvolvimento_de_testes_com_IA/)**:
    * Automação completa do fluxo de testes E2E (End-to-End) para uma aplicação web (AcordeLab) usando Selenium.
    * Criação de um pipeline que gera Casos de Uso, Cenários de Teste e scripts Selenium funcionais a partir de um único prompt.
    * Aplicação de Fine-Tuning (GPT-3.5-Turbo) para forçar a geração de Casos de Uso em um formato estruturado específico.
    * Uso de JSON Mode para gerar dados de teste.
    * Implementação de RAG (Retrieval-Augmented Generation) com Embeddings (Faiss) para seleção automática de arquivos de contexto (HTML/CSS/JS) relevantes para o teste.

5.  **[OpenAI: avalie e otimize o seu código com Code Interpreter](./5.OpenAI_avalie_otimize_seu_código_com_Code_Interpreter/)**:
    * Análise avançada de algoritmos e complexidade (Notação Big O) em um projeto de alocação de tarefas (DevOps).
    * Implementação de Function Calling para orquestrar múltiplas ferramentas.
    * Criação de um assistente principal "orquestrador" que delega análises complexas (complexidade de tempo, complexidade de memória, PEP 8) para sub-assistentes especialistas.

***Clique nos links acima para explorar os arquivos de cada módulo.***

## 🎓 Certificações

Os certificados de conclusão de cada um dos 5 cursos desta formação (em formato `.png`) podem ser encontrados dentro das respectivas pastas de curso neste repositório, documentando a conclusão e o aprendizado adquirido em cada etapa.

## 📝 Licença

O conteúdo deste repositório está licenciado sob a [Licença MIT](LICENSE).

Sinta-se à vontade para explorar o código para fins de aprendizado, mas lembre-se de dar o devido crédito se utilizá-lo como base para seus próprios projetos.