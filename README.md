# Dashboard de Vendas - AdventureWorks - Teste De Habilidade Hexagon 

Mini painel em Streamlit para análise de vendas da base AdventureWorks.

Demo local: http://localhost:8501

## Objetivo

Atender aos requisitos do desafio com um painel simples e funcional:
- Manipulação de dados com Pandas
- Duas visualizações com Plotly
- Interface web com Streamlit
- Filtros interativos (período, produto, região)

## Pré-requisitos

- Python 3.13+ instalado
- Arquivo do projeto

## Execução (Como rodar - passo a passo)

```bash
# 1 Verifique se o Python está instalado
No PowerShell digite o comando: 
---> python --version

Se aparecer a versão do Python, está ok. Se der erro, instale o Python 3.13.6 (site oficial) e marque “Add Python to PATH” durante a instalação.
----------------------------------------------------------------------------------------------
#2 Abra o PowerShell dentro da pasta do projeto
No Explorador de Arquivos, vá até a pasta do projeto, clique com o botão direito em uma área vazia e escolha “Abrir no Terminal” ou “Abrir no PowerShell”.
-----------------------------------------------------------------------------------------------
#3 Instale as dependências (bibliotecas necessárias)
No PowerShell digite o comando: 
---> pip install streamlit pandas plotly
-----------------------------------------------------------------------------------------------
#4 Rode o dashboard
No PowerShell digite o comando: 
---> python -m streamlit run src\dashboard.py

O dashboard deve abrir automaticamente. Caso não abra, aguarde alguns segundos e acesse: http://localhost:8501.
-----------------------------------------------------------------------------------------------
#5 Dicas rápidas:

Se o Streamlit pedir um e-mail na primeira execução, pressione Enter ou Adicione um e-mail para seguir.

```

**Acessar:** http://localhost:8501

##  Funcionalidades

### KPI Total Vendas
- Vendas totais no período filtrado

### Filtros 
- Período (seleção de datas)
- Produto (seleção única)
- Região (seleção única)

### Visualizações (Plotly)
- **Gráfico de barras**: Vendas por produto
- **Gráfico de linha**: Evolução temporal das vendas

## Estrutura do Projeto

```
projet/
├── data/
│   └── raw/
│       └── sales_base.csv  # Dados de vendas AdventureWorks
├── docs/
│   └── CONSULTA_SQL.md        # Query utilizada no SSMS
│ 
├── docs_extra/               # Codigos 
│   └── MANIPULACAO_DADOS.md
│   └── VISUALIZACOES_PLOTLY.md
│   └── DASHBOARD_STREAMLIT.md
│ 
├── src/
│     └── dashboard.py        # Dashboard Streamlit
│ 
├── README.md             # Documentação
│ 
└──requirements.txt       # Dependências Python


```

## Tecnologias

- **Streamlit**: Framework web para dashboards
- **Pandas**: Manipulação e análise de dados
- **Plotly**: Gráficos interativos
- **Python**: Linguagem de programação

##  Requisitos do Desafio Atendidos

✔ **Manipulação com Pandas:** Carregamento, filtros e agrupamentos
✔ **Visualizações Plotly:** Gráfico de barras e linha
✔ **Dashboard Streamlit:** Interface com filtros e KPI
✔ **Usabilidade:** Interface simples

