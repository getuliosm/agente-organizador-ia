# 🤖 Agente Organizador de Arquivos + Integração Trello

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Anthropic](https://img.shields.io/badge/IA-Claude%20(Anthropic)-orange.svg)](https://www.anthropic.com/)
[![Trello](https://img.shields.io/badge/API-Trello-blue.svg)](https://trello.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![DIO](https://img.shields.io/badge/Desafio-DIO.me-purple.svg)](https://dio.me/)

> **Desafio DIO.IO:** Criando um Agente de IA com Python, Engenharia de Prompt e Integração com Ferramentas

---

## 📋 Índice

- [Sobre o Projeto](#-sobre-o-projeto)
- [Funcionalidades](#-funcionalidades)
- [Demonstração](#-demonstração)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Arquitetura do Agente](#-arquitetura-do-agente)
- [Instalação](#-instalação)
- [Como Usar](#-como-usar)
- [Integração com Trello](#-integração-com-trello)
- [Gestão do Projeto](#-gestão-do-projeto)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Engenharia de Prompt](#-engenharia-de-prompt)
- [Licença](#-licença)
- [Autor](#-autor)

---

## 🎯 Sobre o Projeto

Este projeto implementa **dois agentes de IA** desenvolvidos em Python:

### 1️⃣ **Agente Organizador de Arquivos**
Sistema inteligente que classifica e organiza arquivos automaticamente usando IA (Claude da Anthropic) para analisar o conteúdo e determinar a categoria mais adequada.

### 2️⃣ **Agente de Automação do Trello**
Bot que conecta com a API do Trello para automatizar tarefas de gerenciamento de projetos, permitindo criar, listar e mover cards programaticamente.

O projeto demonstra conceitos de **AI Agents**, **Engenharia de Prompt**, **Integração de APIs** e **Automação de Fluxos de Trabalho**.

---

## ✨ Funcionalidades

### Agente Organizador de Arquivos (`agente.py`)
- 🔍 **Observação:** Monitora uma pasta de entrada
- 🧠 **Análise Inteligente:** Usa IA para classificar arquivos por conteúdo
- 📁 **Categorização:** Organiza em 7 categorias predefinidas
- 🔄 **Loop Contínuo:** Processa arquivos automaticamente
- 📊 **Logging:** Registra todas as ações executadas

### Agente Trello (`agente_trello.py`)
- 📋 **Listar Colunas:** Visualiza todas as listas do board
- 📝 **Listar Cards:** Exibe todos os cards do projeto
- ➕ **Criar Cards:** Adiciona novos cards em qualquer coluna
- 🔄 **Mover Cards:** Transfere cards entre colunas automaticamente
- 🤖 **Menu Interativo:** Interface CLI amigável

---

## 🎬 Demonstração

### Menu Principal do Agente Trello
![Menu do Agente](screenshots/agente_trello_menu.png)

### Criando um Card
![Criar Card](screenshots/agente_trello_criar_card.png)

### Movendo Cards entre Colunas
![Mover Card](screenshots/agente_trello_mover_card.png)

### Board do Trello Atualizado
![Trello Board](screenshots/trello_board_completo.png)

### Código Fonte
![Código](screenshots/agente_trello_codigo.png)

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Descrição |
|------------|-----------|
| **Python 3.8+** | Linguagem principal |
| **Claude (Anthropic)** | IA para análise de conteúdo |
| **Trello API** | Automação de gerenciamento de projetos |
| **requests** | Cliente HTTP para APIs |
| **python-dotenv** | Gerenciamento de variáveis de ambiente |
| **Git/GitHub** | Controle de versão e repositório |

---

## 🏗️ Arquitetura do Agente

O projeto segue o padrão clássico de **AI Agents** com três fases:

┌─────────────┐
│  OBSERVAR   │ → Monitora entrada/recebe comandos
└──────┬──────┘
│
▼
┌─────────────┐
│   PENSAR    │ → IA analisa e decide ação
└──────┬──────┘
│
▼
┌─────────────┐
│    AGIR     │ → Executa ação (organizar/criar card)
└─────────────┘

### Ciclo do Agente Organizador:
1. **OBSERVAR:** Detecta novos arquivos
2. **PENSAR:** Claude analisa o conteúdo
3. **AGIR:** Move para pasta apropriada

### Ciclo do Agente Trello:
1. **OBSERVAR:** Recebe comando do usuário
2. **PENSAR:** Valida e busca informações na API
3. **AGIR:** Executa operação no Trello

---

## 📦 Instalação

### Pré-requisitos
- Python 3.8 ou superior
- Conta na Anthropic (para API do Claude)
- Conta no Trello (para automação)
- Git instalado

### Passo a Passo

#### 🐧 Linux / 🍎 macOS
```bash
# 1. Clone o repositório
git clone https://github.com/getuliosm/agente-organizador-ia.git
cd agente-organizador-ia

# 2. Execute o script de instalação
chmod +x install.sh
./install.sh
```

#### 🪟 Windows
```cmd
# 1. Clone o repositório
git clone https://github.com/getuliosm/agente-organizador-ia.git
cd agente-organizador-ia

# 2. Execute o script de instalação
install.bat
```

#### 📝 Instalação Manual
```bash
# 1. Criar ambiente virtual
python -m venv venv

# 2. Ativar ambiente
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Configurar credenciais
cp .env.example .env
# Edite o arquivo .env com suas chaves
```

---

## 🚀 Como Usar

### Agente Organizador de Arquivos

```bash
# 1. Configure suas credenciais no .env
ANTHROPIC_API_KEY=sua_chave_aqui

# 2. Execute o agente
python agente.py
```

O agente irá:
- Criar as pastas de entrada e saída
- Monitorar a pasta `entrada/`
- Organizar arquivos automaticamente em categorias

### Agente Trello

```bash
# 1. Configure credenciais no arquivo agente_trello.py
API_KEY = "sua_api_key"
TOKEN = "seu_token"
BOARD_ID = "id_do_seu_board"

# 2. Execute o agente
python agente_trello.py
```

#### Menu Interativo:
```
1. Listar todas as colunas (listas)
2. Listar todos os cards
3. Criar um novo card
4. Mover um card para outra coluna
5. Sair
```

---

## 📂 Estrutura do Projeto

agente-organizador-ia/
├── 📄 agente.py                 # Agente organizador de arquivos
├── 📄 agente_trello.py          # Agente de automação Trello
├── 📄 prompts.py                # Engenharia de prompt
├── 📄 requirements.txt          # Dependências Python
├── 📄 README.md                 # Este arquivo
├── 📄 LICENSE                   # Licença MIT
├── 📄 .env.example              # Template de configuração
├── 📄 .gitignore                # Arquivos ignorados pelo Git
├── 🔧 install.sh                # Script instalação Linux/Mac
├── 🔧 install.bat               # Script instalação Windows
├── 📁 entrada/                  # Pasta de arquivos a organizar
├── 📁 saida/                    # Pastas organizadas por categoria
└── 📁 screenshots/              # Imagens de demonstração
├── agente_trello_menu.png
├── agente_trello_criar_card.png
├── agente_trello_mover_card.png
├── agente_trello_codigo.png
└── trello_board_completo.png

---

## 🎓 Engenharia de Prompt

O arquivo `prompts.py` demonstra **6 técnicas de engenharia de prompt**:

### 1. **Definição de Persona**
```python
Você é um assistente especializado em organização de arquivos...
```

### 2. **Tarefa Clara e Específica**
```python
Analise o conteúdo do arquivo e determine a categoria mais adequada...
```

### 3. **Contexto Detalhado**
```python
Categorias disponíveis: documentos_fiscais, trabalho, estudos...
```

### 4. **Exemplos (Few-Shot Learning)**
```python
Exemplos:
- nota_fiscal.pdf → documentos_fiscais
- relatorio.docx → trabalho
```

### 5. **Restrições e Regras**
```python
IMPORTANTE: Retorne APENAS o nome da categoria, sem explicações...
```

### 6. **Formato de Saída**
```python
Retorne no formato JSON: {"categoria": "nome_da_categoria"}
```

Essas técnicas garantem **respostas precisas e consistentes** da IA.

---

## 📜 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

## 👨‍💻 Autor

**Getúlio S. Maciel**

- GitHub: [@getuliosm](https://github.com/getuliosm)
- LinkedIn: [Getúlio Maciel](https://www.linkedin.com/in/getulio-maciel/)
- Email: getulioadmredes@gmail.com

---

## 🎯 Desafio DIO.me

Este projeto foi desenvolvido como parte do desafio **"Criando um Agente de IA"** da plataforma [DIO.me](https://dio.me/).

### Requisitos Atendidos:
✅ Python como linguagem principal  
✅ Uso de IA (Claude da Anthropic)  
✅ Engenharia de Prompt documentada  
✅ Padrão AI Agents (Observar → Pensar → Agir)  
✅ Integração com ferramentas externas (Trello API)  
✅ Repositório público no GitHub  
✅ Documentação completa  

---

## 🙏 Agradecimentos

- **DIO.me** - Pela plataforma e desafio
- **Anthropic** - Pela API do Claude
- **Trello** - Pela API de automação
- **Comunidade Python** - Pelas bibliotecas incríveis

---

⭐ **Se este projeto foi útil, deixe uma estrela no GitHub!** ⭐
