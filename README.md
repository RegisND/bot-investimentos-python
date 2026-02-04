# 🤖 Bot de Monitoramento de Investimentos

> Automação RPA desenvolvida em Python para extração de indicadores financeiros (FIIs e Ações) e geração de relatórios automáticos.

https://github.com/user-attachments/assets/9baf7ef3-2a51-4834-92b8-5f4f94b474cc.mp4

## 🛠 Tecnologias Utilizadas

![Python](https://img.shields.io/badge/Python-3.10-blue?style=for-the-badge&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-Web%20Scraping-43B02A?style=for-the-badge&logo=selenium&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Science-150458?style=for-the-badge&logo=pandas&logoColor=white)

## ⚙️ Funcionalidades

- **Coleta Inteligente:** Identifica automaticamente o ativo no site Investidor10.
- **Tratamento de Dados:** Extrai Preço, P/VP, Dividend Yield e Valorização utilizando estratégias de leitura em bloco e busca específica.
- **Bypass de Proteção:** Utiliza User-Agents e modo Kiosk para simular navegação humana.
- **Relatório Excel:** Consolida os dados em uma planilha e a abre automaticamente na tela ao final.

## 🚀 Como Rodar

```bash
# Clone o repositório
git clone [https://github.com/regisnd/bot-investimentos-python.git](https://github.com/regisnd/bot-investimentos-python.git)

# Instale as dependências
pip install -r requirements.txt

# Execute o bot
python app.py


