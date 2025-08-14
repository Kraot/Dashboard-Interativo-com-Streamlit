# Visualizações com Plotly Codigos

## Gráfico de Barras - Vendas por Produto

```python
product_sales = filtered_df.groupby('ProductName')['TotalDue'].sum()
fig_product = px.bar(x=product_sales.index, y=product_sales.values, title="Vendas por Produto",labels={'x': 'Produto', 'y': 'Valor Total'})
st.plotly_chart(fig_product, use_container_width=True)
```


## Gráfico de Linhas - Vendas ao Longo do Tempo

```python
monthly_sales = filtered_df.groupby('MonthYear')['TotalDue'].sum().reset_index()
monthly_sales['MonthYear'] = monthly_sales['MonthYear'].astype(str)
fig_timeline = px.line(monthly_sales, x='MonthYear', y='TotalDue', title="Vendas Mensais", labels={'MonthYear': 'Tempo', 'TotalDue': 'Valor Total'})
st.plotly_chart(fig_timeline, use_container_width=True)
```


