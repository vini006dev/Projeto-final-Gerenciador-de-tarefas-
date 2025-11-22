
# 📝 Gerenciador de Tarefas em Python

Este projeto é um sistema simples de gerenciamento de tarefas utilizando **Python** e **JSON** para armazenamento dos dados.
Ele permite criar, atualizar, concluir, arquivar e excluir tarefas de forma organizada, além de gerar relatórios completos.

---

## 🚀 Funcionalidades

O sistema oferece:

* **Criar tarefas**
* **Selecionar a próxima tarefa** com base na urgência
* **Atualizar prioridade**
* **Concluir tarefa** e registrar data
* **Arquivar automaticamente tarefas concluídas há mais de 7 dias**
* **Excluir tarefa (exclusão lógica)**
* **Relatório completo de tarefas**
* **Relatório apenas de tarefas arquivadas**
* **Armazenamento em arquivo JSON**

---

## 📁 Estrutura do Projeto

```
📦 GerenciadorTarefas
 ├── tarefas.json        # Banco de dados local
 └── tarefas.py             # Código principal
```

O arquivo `tarefas.json` é criado automaticamente caso não exista.

---

## ▶️ Como executar

1. Certifique-se de ter o **Python 3** instalado.
2. Baixe ou clone o repositório:

   ```bash
   git clone https://github.com/seu-usuario/seu-repositorio.git
   ```
3. Execute o sistema:

   ```bash
   python main.py
   ```

---

## 🧠 Como funciona

* Todas as tarefas recebem um **ID automático**.
* Dados como título, descrição, prioridade, origem e datas são armazenados em JSON.
* O sistema utiliza um **menu interativo** para facilitar o uso.
* A lógica de arquivamento considera tarefas concluídas há **mais de 7 dias**.

---

## 📌 Campos de cada tarefa

Cada tarefa salva no arquivo JSON possui:

* `id`
* `titulo`
* `descricao`
* `prioridade` (urgente, alta, media, baixa)
* `origem` (email, telefone, chamado)
* `status` (pendente, fazendo, concluída, arquivado, excluída)
* `data_criacao`
* `data_conclusao`

---

## ✔ Checklist do Projeto

* [x] JSON como banco de dados
* [x] Criação automática do arquivo
* [x] Funções organizadas com docstrings
* [x] Menu interativo
* [x] Exclusão lógica
* [x] Arquivamento automático
* [x] Relatórios completos

---

## 👨‍💻 Grupo

| Integrante | GitHub |
|-------------|---------|
| <img src="https://github.com/SamDevFocus.png" width="80" style="border-radius:50%"> <br> **Samuel C. De Souza** <br> 📍 Desenvolvedor e estudante de Análise e Desenvolvimento de Sistemas <br> 💬 Transformando curiosidade em conhecimento e desafios em conquistas. | [github.com/SamDevFocus](https://github.com/SamDevFocus) |
| <img src="https://github.com/Vini006dev.png" width="80" style="border-radius:50%"> <br> **Vinicius Araujo Alves** <br> 📍 Desenvolvedor e estudante de Análise e Desenvolvimento de Sistemas <br> 💬 Focado em evoluir como programador e transformar desafios em aprendizado constante. | [github.com/Vini006dev](https://github.com/Vini006dev) |

---