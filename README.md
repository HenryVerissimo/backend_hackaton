# 🚀 PokéTracker - Hackathon SENAC

O **PokéTracker** é uma aplicação Full Stack desenvolvida para o Hackathon do SENAC. A plataforma permite que usuários explorem o universo Pokémon consumindo dados da [PokeAPI](https://pokeapi.co/), com funcionalidades de busca, visualização detalhada e um sistema de favoritos persistido em banco de dados.

---

## 🛠️ Tecnologias Utilizadas

### **Frontend**
* **Linguagens:** HTML5, CSS3 e JavaScript (ES6+).
* **Consumo de API:** Fetch API para integração com a PokéAPI.
* **Servidor Web:** Apache (Porta 80).

### **Backend**
* **Framework:** Python com **FastAPI**.
* **Banco de Dados:** MongoDB Atlas (Cloud).
* **Execução:** Script nativo via `python main.py`.

---

## 📐 Arquitetura do Projeto

O projeto segue um modelo cliente-servidor onde o Frontend interage diretamente com a API pública de Pokémon e utiliza o nosso Backend em Python para gerenciar a persistência de dados.

### **Endpoints da API (FastAPI)**

| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| `POST` | `/favorites` | Recebe e armazena os dados de um Pokémon no MongoDB. |
| `GET` | `/favorites` | Retorna a lista completa de todos os Pokémons favoritados. |

---

## 🚀 Como Executar o Projeto

### 1. Backend (Python + FastAPI)
Certifique-se de ter o Python instalado e as bibliotecas `fastapi`, `uvicorn` e `pymongo` configuradas, além de um arquivo .env com a URI do banco MongoDB.

```bash
# Acesse a pasta do backend
cd backend
```
```bash
# Inicie o servidor
python main.py
```
