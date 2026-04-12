# 🗳️ Quiz de Espectro Político - Backend Python

Este é um projeto de aplicação web focado na construção de lógica de processamento de dados e gerenciamento de estados utilizando **Python** e o micro-framework **Flask**.

> **Nota Técnica:** Este projeto foi desenvolvido com foco total no **Backend**. A interface visual (Frontend) foi gerada com auxílio de IA para servir de suporte à visualização da lógica implementada no servidor.

---

## 🚀 Desafios Técnicos Resolvidos (Foco em Backend)

O objetivo principal foi criar um sistema de quiz funcional que lidasse com o fluxo de dados entre o servidor e o usuário de forma eficiente:

- **Gerenciamento de Sessão (State Management):** Utilização do `session` do Flask para persistir o progresso do usuário e a pontuação acumulada entre as requisições HTTP, garantindo a integridade dos dados durante a navegação.

- **Algoritmo de Classificação:** Implementação de uma lógica de mapeamento que traduz valores numéricos brutos em 13 faixas distintas de classificação política através de funções Python.

- **Tratamento de Rotas e Verbos HTTP:** Organização de rotas `GET` para renderização e `POST` para captura e processamento de dados de formulários.

- **Integração com Template Engine:** Uso de **Jinja2** para injetar lógica de Backend diretamente no HTML, permitindo que a interface mude dinamicamente conforme o progresso do quiz.

- **Lógica de Normalização:** Cálculo matemático para converter a pontuação final em uma escala percentual para o posicionamento dinâmico de elementos no frontend.

---

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python 3.x  
- **Framework:** Flask  
- **Template Engine:** Jinja2  
- **Estilização:** CSS3 (Flexbox/Grid)

---

## 📁 Estrutura do Projeto

```text
├── app.py              # Core da aplicação: Rotas, lógica de negócio e dados
├── templates/          # Camada de visualização (Renderização via Jinja2)
│   ├── quiz.html       # Template dinâmico de perguntas
│   └── resultado.html  # Processamento e exibição do resultado final
└── README.md
```

---

## ⚙️ Como Instalar e Rodar

1. Clone o repositório:
```
git clone https://github.com/seu-usuario/seu-repositorio
cd seu-repositorio
```

2. Instale as dependências:
```
pip install flask
```

3. Execute a aplicação:
```
python app.py
```

---

## 📈 Próximas Implementações (Roadmap)

O projeto está em constante evolução. Os próximos passos focam em persistência e escalabilidade:

- **Persistência de Dados (SQL):** Migração do armazenamento de perguntas e logs de resultados para um banco de dados relacional (SQLite/PostgreSQL) utilizando SQLAlchemy.

- **Hospedagem em Nuvem:** Deploy da aplicação no PythonAnywhere para torná-la acessível publicamente via URL.

- **Banco de Dados na Nuvem:** Integração com banco de dados gerenciado para garantir persistência dos dados.

- **Dashboard Administrativo:** Criação de uma área protegida para visualizar estatísticas globais e métricas do sistema.

---

## 👨‍💻 Autor

Desenvolvido por **Paulo Renato**
