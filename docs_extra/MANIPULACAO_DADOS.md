# Manipulação de Dados com Pandas Codigos

## Carregamento dos Dados

```python
df = pd.read_csv(csv_path, sep=';', header=None)
df.columns = ['OrderDate', 'TotalDue', 'StateProvinceID', 'ProductName']
df['OrderDate'] = pd.to_datetime(df['OrderDate'])
df['TotalDue'] = df['TotalDue'].str.replace(',', '.').astype(float)
```
Carrega CSV, nomeia colunas, converte tipos de dados.

## Filtros Interativos Aprimorados

```python
start_date = st.sidebar.date_input("Data Inicial:", value=min_date)
end_date = st.sidebar.date_input("Data Final:", value=max_date)
selected_product = st.sidebar.selectbox("Produto:", products)
selected_region = st.sidebar.selectbox("Região:", regions)
```
Quatro filtros: data inicial, data final, produto e região.

## Aplicação dos Filtros

```python
if start_date and end_date:
    filtered_df = filtered_df[
        (filtered_df['OrderDate'].dt.date >= start_date) & 
        (filtered_df['OrderDate'].dt.date <= end_date)
    ]
if selected_product != 'Todos':
    filtered_df = filtered_df[filtered_df['ProductName'] == selected_product]
```
Filtra dados conforme seleção do usuário com validação.

## Resumos de Vendas

```python
product_sales = filtered_df.groupby('ProductName')['TotalDue'].sum()
monthly_sales = filtered_df.groupby('MonthYear')['TotalDue'].sum()
```
Agrupa vendas por produto e por período.

