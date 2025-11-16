import pyodbc
import pandas as pd
import plotly.express as px
import streamlit as st

conn = pyodbc.connect(
    'DRIVER={SQL Server};'
    'SERVER=DESKTOP-4F0IPHD;' 
    'DATABASE=selesdata;'     
    'Trusted_Connection=yes;'
)

st.title("📊 Sales Analytics Dashboard")
st.markdown("تحلیل داده‌های فروش با SQL Server + Python + Plotly")


query_products = """
SELECT p.Name AS Product, SUM(o.Quantity * p.Price) AS TotalSales
FROM Orders o
JOIN Products p ON o.ProductID = p.ProductID
GROUP BY p.Name;
"""
df_products = pd.read_sql(query_products, conn)
fig1 = px.bar(df_products, x="Product", y="TotalSales", title=" فروش به ازای هر محصول", color="Product")
st.plotly_chart(fig1)


query_monthly = """
SELECT FORMAT(OrderDate, 'yyyy-MM') AS Month, SUM(o.Quantity * p.Price) AS TotalSales
FROM Orders o
JOIN Products p ON o.ProductID = p.ProductID
GROUP BY FORMAT(OrderDate, 'yyyy-MM')
ORDER BY Month;
"""
df_monthly = pd.read_sql(query_monthly, conn)
fig2 = px.line(df_monthly, x="Month", y="TotalSales", title=" فروش ماهانه", markers=True)
st.plotly_chart(fig2)


query_region = """
SELECT c.Region, SUM(o.Quantity * p.Price) AS RegionSales
FROM Orders o
JOIN Customers c ON o.CustomerID = c.CustomerID
JOIN Products p ON o.ProductID = p.ProductID
GROUP BY c.Region;
"""
df_region = pd.read_sql(query_region, conn)
fig3 = px.pie(df_region, values="RegionSales", names="Region", title=" فروش به تفکیک منطقه")
st.plotly_chart(fig3)

conn.close()
