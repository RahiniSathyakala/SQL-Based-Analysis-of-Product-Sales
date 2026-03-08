# --------------------------------------
# Task 5: SQL Based Product Sales Analysis
# --------------------------------------

import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("Chinook_Sqlite.sqlite")

# --------------------------------------
# 1 Top Selling Products
# --------------------------------------

query1 = """
SELECT t.Name AS Track,
       SUM(il.Quantity) AS Total_Sold
FROM InvoiceLine il
JOIN Track t ON il.TrackId = t.TrackId
GROUP BY t.Name
ORDER BY Total_Sold DESC
LIMIT 10
"""

top_products = pd.read_sql(query1, conn)

print("\nTop Selling Products")
print(top_products)

# --------------------------------------
# 2 Revenue by Country
# --------------------------------------

query2 = """
SELECT BillingCountry,
       SUM(Total) AS Revenue
FROM Invoice
GROUP BY BillingCountry
ORDER BY Revenue DESC
"""

revenue_country = pd.read_sql(query2, conn)

print("\nRevenue by Country")
print(revenue_country)

# --------------------------------------
# 3 Monthly Sales Performance
# --------------------------------------

query3 = """
SELECT strftime('%Y-%m', InvoiceDate) AS Month,
       SUM(Total) AS Monthly_Revenue
FROM Invoice
GROUP BY Month
ORDER BY Month
"""

monthly_sales = pd.read_sql(query3, conn)

print("\nMonthly Sales")
print(monthly_sales)

# --------------------------------------
# 4 Product Sales with JOIN
# --------------------------------------

query4 = """
SELECT a.Name AS Artist,
       COUNT(il.InvoiceLineId) AS Sales_Count
FROM InvoiceLine il
JOIN Track t ON il.TrackId = t.TrackId
JOIN Album al ON t.AlbumId = al.AlbumId
JOIN Artist a ON al.ArtistId = a.ArtistId
GROUP BY a.Name
ORDER BY Sales_Count DESC
LIMIT 10
"""

artist_sales = pd.read_sql(query4, conn)

print("\nTop Artists by Sales")
print(artist_sales)

# --------------------------------------
# 5 Bonus: Ranking Products
# --------------------------------------

query5 = """
SELECT Name,
       SUM(il.Quantity) AS Total_Sold,
       RANK() OVER (ORDER BY SUM(il.Quantity) DESC) AS Sales_Rank
FROM InvoiceLine il
JOIN Track t ON il.TrackId = t.TrackId
GROUP BY Name
LIMIT 10
"""

rank_products = pd.read_sql(query5, conn)

print("\nRanked Products")
print(rank_products)

# Close connection
conn.close()

print("\nSQL Analysis Completed Successfully")