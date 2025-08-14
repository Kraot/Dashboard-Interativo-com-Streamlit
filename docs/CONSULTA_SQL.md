# Consulta SQL - Extração dos Dados

## Query Utilizada no SSMS

Esta consulta foi executada no SQL Server Management Studio para extrair os dados da base AdventureWorks2019 e gerar o arquivo CSV:

```SQL
USE AdventureWorks2019;

SELECT
    h.OrderDate,                 -- Data do pedido
    h.TotalDue,                  -- Valor total do pedido
    sp.StateProvinceID,          -- Região (via ShipToAddress -> Address -> StateProvince)
    p.Name AS ProductName        -- Produto
FROM Sales.SalesOrderHeader AS h
JOIN Sales.SalesOrderDetail AS d
  ON d.SalesOrderID = h.SalesOrderID
JOIN Production.Product AS p
  ON p.ProductID = d.ProductID
JOIN Person.Address AS a
  ON a.AddressID = h.ShipToAddressID
JOIN Person.StateProvince AS sp
  ON sp.StateProvinceID = a.StateProvinceID;
```

## Estrutura dos Dados Extraídos

- **OrderDate**: Data do pedido (formato datetime)
- **TotalDue**: Valor total do pedido (formato decimal)
- **StateProvinceID**: ID da região/estado (formato int)
- **ProductName**: Nome do produto (formato varchar)

## Resultado

- **121,317 registros** extraídos
- **Período**: 2011-2014
- **Arquivo gerado**: `data/raw/sales_base.csv`


## Como Reproduzir

1. Conectar ao SQL Server com base AdventureWorks2019
2. Executar a query acima
3. Exportar resultados para CSV
4. Salvar como `data/raw/sales_base.csv`
