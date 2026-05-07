# 🎬 Sistema de Gestão de Cinema (CineMax)

Este projeto é um **Sistema de Informação** desenvolvido para gerenciar uma rede de cinemas. Ele permite o controle de filmes, organização de sessões e registro de público, utilizando uma arquitetura robusta e escalonável.

## 🚀 Tecnologias Utilizadas

* **Linguagem:** Python 3.x
* **Banco de Dados:** SQLite
* **Modelagem:** UML (Diagramas de Caso de Uso, Classes, Atividades e Sequência)
* **Arquitetura:** MVC + Service + Repository (Camadas)

## 🏗️ Arquitetura do Projeto

O sistema foi estruturado seguindo o padrão de camadas para garantir a separação de responsabilidades:

* **View:** Interface de linha de comando (CLI) para interação com o usuário.
* **Controller:** Mediador entre a View e a Lógica de Negócio.
* **Service:** Onde residem as Regras de Negócio (validações de horários, intervalos, etc).
* **Repository:** Camada de persistência responsável pelas operações diretas no SQLite.
* **Model:** Representação das entidades do domínio.

## 📋 Requisitos Funcionais (Principais)

1. **RF01:** Cadastrar e gerenciar filmes (título, duração, gênero).
2. **RF02:** Configurar sessões vinculando filme, sala e horário.
3. **RF03:** Registro de público por sessão.
4. **RF04:** Consulta de catálogo por cinema.
5. **RF05:** Relatórios de totalização de público.

## 🛠️ Como Instalar e Executar

Siga os passos abaixo para rodar o projeto em sua máquina local:

### 1. Baixe o Repositório do GIT HUB abaixo:
- [https://github.com/ThalekoKiler/atividade06052026]

### 2. Abra a pasta no VSCODE e execute no terminal o comando (OBS: Precisa estar selecionado a pasta correta)
```bash
python main.py
