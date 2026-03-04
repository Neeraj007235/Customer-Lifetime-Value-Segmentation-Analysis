import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def clean_data(df):
    df = df.dropna(subset=['Customer ID'])
    df = df[~df['Invoice'].astype(str).str.startswith('C')]
    df = df[df['StockCode'].str.isnumeric()]
    df = df[(df['Quantity'] > 0) & (df['Price'] > 0)]
    df = df.dropna(subset=['Description'])
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    df['TotalPrice'] = df['Quantity'] * df['Price']
    df = df.drop_duplicates()
    return df