# Sistema de Cadastro de Produtos

## 1. Descrição do sistema

Este projeto é um sistema web para cadastro e gerenciamento de produtos.

O sistema permite:
- Cadastrar produtos com nome, preço, categoria e imagem.
- Listar os produtos cadastrados.
- Editar informações dos produtos.
- Excluir produtos.
- Pesquisar produtos pelo nome.
- Organizar os produtos em ordem alfabética.
- Armazenar os dados em um banco de dados relacional.

### Tecnologias utilizadas

- **Python:** linguagem de programação.
- **Flask:** framework para desenvolvimento web.
- **Flask-SQLAlchemy:** integração entre Flask e banco de dados.
- **SQLite:** banco de dados relacional.
- **HTML:** estrutura das páginas.
- **Jinja2:** mecanismo de templates utilizado pelo Flask.

## 2. Como executar o projeto localmente

### Pré-requisitos

- Python instalado.
- Git instalado.

### Passo 1 – Clonar o repositório

bash
git clone URL_DO_REPOSITORIO


Substitua `URL_DO_REPOSITORIO` pelo endereço do repositório no GitHub.

### Passo 2 – Acessar a pasta do projeto

bash
cd NOME_DA_PASTA


### Passo 3 – Criar o ambiente virtual

bash
python -m venv venv


### Passo 4 – Ativar o ambiente virtual

No Windows:

bash
venv\Scripts\activate


### Passo 5 – Instalar as dependências

bash
pip install flask flask-sqlalchemy


### Passo 6 – Executar o sistema

bash
python -m flask --app app run --debug


Após iniciar, acesse no navegador:

http://127.0.0.1:5000

## 3. Comandos Git utilizados

Os comandos abaixo foram utilizados para inicializar o repositório, adicionar os arquivos, registrar alterações e enviar o projeto para o GitHub.

### Descrição dos comandos

- git init — Inicializa um repositório Git local.
- git status — Exibe o estado dos arquivos do projeto.
- git add . — Adiciona os arquivos para serem incluídos no próximo commit.
- git commit -m "Mensagem" — Registra as alterações no histórico do Git.
- git branch -M main — Define o nome da branch principal como main.
- git remote add origin URL — Conecta o repositório local ao repositório remoto do GitHub.
- git push -u origin main — Envia os arquivos e commits para o GitHub.

### Exemplo de sequência de comandos

### Exemplo de sequência de comandos

bash
- git init
- git add .
- git commit -m "Primeiro commit do sistema"
- git branch -M main
- git remote add origin https://github.com/leonardoandrade020896-eng/prova-flask-ds1-feita.git
- git push -u origin main
