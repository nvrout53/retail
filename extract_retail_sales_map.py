import pandas as pd
import sqlite3
import json

# Connect to the SQLite database
db_file = 'online_retail.db'
conn = sqlite3.connect(db_file)

# Query to get daily sales and running total per country
df = pd.read_sql_query('''
    SELECT Country, DATE(InvoiceDate) AS sale_date, SUM(Quantity) AS items_sold
    FROM retail_data
    GROUP BY Country, sale_date
    ORDER BY Country, sale_date
''', conn)

# Calculate running total per country
df['running_total'] = df.groupby('Country')['items_sold'].cumsum()

# Optionally, add coordinates for each country (example for a few countries)
country_coords = {
    'United Kingdom': [51.509865, -0.118092],
    'France': [48.864716, 2.349014],
    'Germany': [52.520008, 13.404954],
    # Add more as needed
}

# Build the JSON structure
countries = []
for country, group in df.groupby('Country'):
    sales_data = group[['sale_date', 'items_sold', 'running_total']].to_dict(orient='records')
    countries.append({
        'country': country,
        'coordinates': country_coords.get(country, [0, 0]),
        'sales_data': sales_data
    })

result = {
    'description': 'Retail sales data by country, with daily sales and running total.',
    'countries': countries
}

# Write to JSON file
with open('retail_sales_map.json', 'w') as f:
    json.dump(result, f, indent=2)

print('retail_sales_map.json created.')
