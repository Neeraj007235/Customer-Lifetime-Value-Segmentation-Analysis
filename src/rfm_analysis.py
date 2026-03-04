import pandas as pd

def calculate_rfm(df):
    snapshot_date = df['InvoiceDate'].max() + pd.Timedelta(days=1)

    rfm = df.groupby('Customer ID').agg({
        'InvoiceDate': lambda x: (snapshot_date - x.max()).days,
        'Invoice': 'nunique',
        'TotalPrice': 'sum'
    })

    rfm.columns = ['Recency', 'Frequency', 'Monetary']
    
    # Calculate AOV (Average Order Value)
    rfm['AOV'] = rfm['Monetary'] / rfm['Frequency']
    
    # Calculate CLV (Customer Lifetime Value) - using proxy suggested by user
    rfm['CLV'] = rfm['Monetary']  # Proxy CLV
    
    return rfm