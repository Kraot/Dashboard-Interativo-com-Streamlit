import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Dashboard de Vendas - AdventureWorks", layout="wide")

def load_data():
    csv_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'raw', 'sales_base.csv')
    df = pd.read_csv(csv_path, sep=';', header=None)
    df.columns = ['OrderDate', 'TotalDue', 'StateProvinceID', 'ProductName']
    df['OrderDate'] = pd.to_datetime(df['OrderDate'])
    df['TotalDue'] = df['TotalDue'].str.replace(',', '.').astype(float)
    df['Year'] = df['OrderDate'].dt.year
    df['MonthYear'] = df['OrderDate'].dt.to_period('M')
    return df

def main():
    st.title("Dashboard de Vendas - AdventureWorks")
    
    df = load_data()
    
    # Filtros
    st.sidebar.header("Filtros")
    
    min_date = df['OrderDate'].min().date()
    max_date = df['OrderDate'].max().date()
    start_date = st.sidebar.date_input("Data Inicial:", value=min_date, min_value=min_date, max_value=max_date)
    
    end_date = st.sidebar.date_input("Data Final:", value=max_date, min_value=min_date, max_value=max_date)
    
    products = ['Todos'] + sorted(df['ProductName'].unique().tolist())
    selected_product = st.sidebar.selectbox("Produto:", products)
    
    regions = ['Todas'] + sorted(df['StateProvinceID'].unique().tolist())
    selected_region = st.sidebar.selectbox("Região:", regions)
    
    # Aplicar filtros
    filtered_df = df.copy()
    
    if start_date and end_date:
        filtered_df = filtered_df[
            (filtered_df['OrderDate'].dt.date >= start_date) & 
            (filtered_df['OrderDate'].dt.date <= end_date)
        ]
    
    if selected_product != 'Todos':
        filtered_df = filtered_df[filtered_df['ProductName'] == selected_product]
    
    if selected_region != 'Todas':
        filtered_df = filtered_df[filtered_df['StateProvinceID'] == selected_region]
    
    # Verificar se há dados após aplicar filtros
    if filtered_df.empty:
        st.error("⚠️ Nenhum dado encontrado para os filtros selecionados. Tente ajustar o período, produto ou região.")
        st.info("💡 Dica: Verifique se a combinação de filtros está correta ou amplie o período de busca.")
        return
    
    # KPI - Total de Vendas
    total_sales = filtered_df['TotalDue'].sum()
    st.metric("Vendas Totais", f"${total_sales:,.2f}")
    
    # Gráfico de Barras - Vendas por Produto
    st.subheader("Vendas por Produto")
    product_sales = filtered_df.groupby('ProductName')['TotalDue'].sum()
    fig_product = px.bar(x=product_sales.index, y=product_sales.values, title="Vendas por Produto", labels={'x': 'Produto', 'y': 'Valor Total'})
    st.plotly_chart(fig_product, use_container_width=True)
    
    # Gráfico de Linhas - Vendas ao Longo do Tempo
    st.subheader("Vendas ao Longo do Tempo")
    monthly_sales = filtered_df.groupby('MonthYear')['TotalDue'].sum().reset_index()
    monthly_sales['MonthYear'] = monthly_sales['MonthYear'].astype(str)
    fig_timeline = px.line(monthly_sales, x='MonthYear', y='TotalDue', title="Vendas Mensais", labels={'MonthYear': 'Tempo', 'TotalDue': 'Valor Total'})
    st.plotly_chart(fig_timeline, use_container_width=True)

if __name__ == "__main__":
    main()