# 🚀 Chatbot AI - Prototype

Este repositório contém a implementação completa de um protótipo de assistente inteligente, integrando **n8n**, **Groq** e uma base de conhecimento local de exemplo.

## 🏗️ Arquitetura de Containers
A solução utiliza **Docker Compose** para orquestrar três serviços principais, garantindo que o frontend e o backend comuniquem.

| Serviço | Função | Porta |
| :--- | :--- | :--- |
| **Nginx** | Proxy Reverso & Hospedagem do Frontend | 8000 |
| **N8N** | Motor de Automação e IA (Workflow) | 5678 |
| **PostgreSQL** | Base de dados e vetores para persistência do N8N e Embeddings| 5432 |

---

## 🤖 Workflow N8N (prototype_workflow.json)

O workflow fornecido executa dois processos fundamentais:

### 1. Ingestão e Vetorização
* **Trigger**: Manual.
* **Embeddings**: Utiliza o modelo `intfloat/multilingual-e5-large` (Hugging Face) para transformar texto em coordenadas matemáticas.
* **Splitter**: O texto é dividido em blocos (chunks) para garantir que a IA receba contextos precisos e não exceda limites de tokens.
> **Nota**: O texto deve ser armazenado em n8n_files/base_de_conhecimento.txt.

### 2. Agente de IA com RAG
* **Chat Model**: Configurado para usar **Groq (llama-3.1-8b-instant)** pela sua alta velocidade.
* **Ferramenta (Tool)**: O nó `busca_manual` permite que a IA "leia" o seu manual antes de responder.
* **Memória**: Utiliza um `Window Buffer Memory` que identifica cada utilizador pelo `sessionId`.

---

## 🔑 Requisitos para Funcionamento

Para que o projeto execute corretamente, deve configurar as seguintes chaves de API no n8n:

1.  **Groq API Key**: Obtenha em [console.groq.com](https://console.groq.com/).
2.  **Hugging Face API Token**: Necessário para processar os Embeddings [huggingface.co](https://huggingface.co/).
3.  **Ficheiro de Base**: Certifique-se de que o ficheiro `base_de_conhecimento.txt` está na pasta mapeada: `./n8n_files:/home/node/.n8n-files`.

---

## Base de Conhecimento

É preciso que um conteúdo de exemplo seja adicionado ao arquivo `n8n_files/base_de_conhecimento.txt`. O conteúdo atual desse arquivo foi gerado por meio da biblioteca Python chamada Faker utilizando o arquivo `fake_sentences.py`. Para gerar novos dados aleatórios com ele, é necessário seguir os passos:

1. **Instalação**: 
    Crie o ambiente virtual e instale a biblioteca Faker
    ```bash
    python -m venv .venv && .venv/bin/activate && pip install Faker
    ```
2. **Execução**: 
    Execute o sript
    ```bash
    python fake_sentences.py
    ```

--

## 🖥️ Utilização
1. **Variáveis de Ambiente**:
    Copie .env.model para .env
    ```bash
    cp .env.model .env
    ```
2. **Execução dos Containers**:
    ```bash
    docker compose up -d
    ```
3. **N8N**: 
    Acesse a interface do N8N(localhost:5678)
    ```text
    Importe o workflow(prototype_workflow.json)
    Configure os tokens de Grog e Hugging Face
    Execute o workflow de Ingestção e Vetorização da base de conhecimento(n8n_files/base_de_conhecimento.txt)
    Publique o workflow e copie o URL do webhook do chatbot
    ```
4. **Frontend**: 
    ```text
    Modifique a variável N8N_WEBHOOK_UUID no index.html, adicionando o UUID do webhook N8N
    ```
    Acesse o frontend da aplicação(localhost:8000) e teste o chatbot

---

## 📸 Worflow N8N
<p align="center">
  <img src="screenshots/n8n_screenshot1.png" alt="Ingestão de Dados" width="500">
</p>
<p align="center">
  <img src="screenshots/n8n_screenshot2.png" alt="Chatbot" width="500">
</p>

## 📸 Frontend
<p align="center">
  <img src="screenshots/chatbot_screenshot1.png" alt="Interface Chatbot" width="500">
</p>