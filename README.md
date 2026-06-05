# 🗳️ Quiz de Espectro Político - Backend Python

Este é um projeto de aplicação web que identifica o posicionamento político do usuário através de 7 perguntas sobre temas como economia, impostos, leis trabalhistas, liberdades individuais, entre outros.

---

## 🚀 Desafios Técnicos Resolvidos (Foco em Backend)

- **Gerenciamento de Sessão:** Uso do `session` do Flask para guardar o progresso e a pontuação do usuário durante o quiz.

- **Algoritmo de Classificação:** Conversão da pontuação numérica (-28 a +28) em 13 faixas do espectro político (Extrema Esquerda → Extrema Direita).

- **Tratamento de Rotas:** Organização de rotas `GET` para exibição e `POST` para processamento dos dados dos formulários.

- **Banco de Dados:** Utilização do **SQLite** para armazenar nome, pontuação e classificação de cada participante.

- **Lógica de Normalização:** Cálculo matemático para posicionar dinamicamente o ponteiro no gráfico do espectro político.
---
## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python 3.x  
- **Framework:** Flask  
- **Banco de Dados:** SQLite  
- **Estilização:** CSS3 (Flexbox/Grid)

---

## 📁 Estrutura do Projeto  
* ├── app.py  
* ├── db_config.py  
* ├── templates/  
* │   ├── quiz.html  
* │   └── resultado.html  
* ├── quiz_politico.db  
* └── README.md  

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

O projeto está em constante evolução. Os próximos passos incluem:

- **Dashboard Administrativo:** Criação de uma área protegida para visualizar estatísticas globais e métricas do sistema.

- **Mais Perguntas:** Ampliar o banco de perguntas para tornar o quiz mais preciso.

- **Gráficos e Visualizações:** Exibir tendências e distribuição dos resultados em gráficos interativos.

---

## 👨‍💻 Autor

Desenvolvido por **Paulo Renato**
