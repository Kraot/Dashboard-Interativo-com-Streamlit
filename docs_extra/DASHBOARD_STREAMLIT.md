# Dashboard com Streamlit Codigos

## KPI Total Vendas

```python
total_sales = filtered_df['TotalDue'].sum()
st.metric("Vendas Totais", f"${total_sales:,.2f}")
```
Exibe total de vendas no período filtrado.

## Filtros 

```python
start_date = st.sidebar.date_input("Data Inicial:", value=min_date, min_value=min_date, max_value=max_date)
    
end_date = st.sidebar.date_input("Data Final:", value=max_date, min_value=min_date, max_value=max_date)
    

selected_product = st.sidebar.selectbox("Produto:", products)
selected_region = st.sidebar.selectbox("Região:", regions)
```
- **Período:** Dois campos separados (Data Inicial e Final)
- **Limites:** Restrito ao período dos dados (2011-2014)
- **Produto e Região:** Seleção única

## Tratamento de Erros

```python
if filtered_df.empty:
    st.error("⚠️ Nenhum dado encontrado para os filtros selecionados...")
    st.info("💡 Dica: Verifique se a combinação de filtros está correta...")
    return
```


## Visualizações Gráficos

```python
# Gráfico de Barras
fig_product = px.bar(x=product_sales.index, y=product_sales.values, title="Vendas por Produto",
labels={'x': 'Produto', 'y': 'Valor Total'})

# Gráfico de Linhas
fig_timeline = px.line(monthly_sales, x='MonthYear', y='TotalDue', title="Vendas Mensais", labels={'MonthYear': 'Tempo', 'TotalDue': 'Valor Total'})
```

## Interface

```python
st.set_page_config(page_title="Dashboard de Vendas - AdventureWorks", layout="wide")
```


