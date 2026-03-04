import matplotlib.pyplot as plt
import seaborn as sns
import os

def plot_revenue_trend(df, save_path='./reports/figures/revenue_trend.png'):
    """
    Plot monthly revenue trend.
    """
    # Create directory if it doesn't exist
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    
    df['Month'] = df['InvoiceDate'].dt.to_period('M').astype(str)
    monthly_sales = df.groupby('Month')['TotalPrice'].sum().reset_index()
    
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=monthly_sales, x='Month', y='TotalPrice', marker='o')
    plt.title('Monthly Revenue Trend', fontsize=15)
    plt.xlabel('Month')
    plt.ylabel('Total Revenue')
    plt.xticks(rotation=45)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print(f"Revenue Trend Plot Saved to {save_path} ✔")

def plot_top_countries(df, save_path='./reports/figures/top_countries.png'):
    """
    Plot top countries by revenue.
    """
    top_countries = df.groupby('Country')['TotalPrice'].sum().sort_values(ascending=False).head(10)
    
    plt.figure(figsize=(10, 6))
    sns.barplot(x=top_countries.values, y=top_countries.index, palette='viridis')
    plt.title('Top 10 Countries by Revenue', fontsize=15)
    plt.xlabel('Total Revenue')
    plt.ylabel('Country')
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print(f"Top Countries Plot Saved to {save_path} ✔")

def plot_top_products(df, save_path='./reports/figures/top_products.png'):
    """
    Plot top 10 most sold products by quantity.
    """
   
    top_products = df.groupby('Description')['Quantity'].sum().sort_values(ascending=False).head(10)
    
    plt.figure(figsize=(12, 6))
    sns.barplot(x=top_products.values, y=top_products.index, palette='magma')
    plt.title("Top 10 Most Sold Products", fontsize=15)
    plt.xlabel("Total Quantity Sold")
    plt.ylabel("Product")
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print(f"Top Products Plot Saved to {save_path} ✔")

def plot_segment_distribution(rfm, save_path='./reports/figures/segment_distribution.png'):
    """
    Plot customer segment distribution.
    """
    segment_counts = rfm['Segment'].value_counts()
    
    plt.figure(figsize=(8, 8))
    plt.pie(segment_counts, labels=segment_counts.index, autopct='%1.1f%%', 
            colors=sns.color_palette('pastel'), startangle=140)
    plt.title('Customer Segment Distribution', fontsize=15)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print(f"Segment Distribution Plot Saved to {save_path} ✔")

def plot_rfm_clusters(rfm, save_path='./reports/figures/rfm_clusters.png'):
    """
    Visualize K-Means clusters (Frequency vs Recency).
    """
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=rfm, x='Recency', y='Frequency', hue='Cluster', palette='Set1')
    plt.title('RFM Clusters: Frequency vs Recency', fontsize=15)
    plt.xlabel('Recency')
    plt.ylabel('Frequency')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print(f"RFM Clusters Plot Saved to {save_path} ✔")

def plot_distributions(rfm, save_path='./reports/figures/rfm_distributions.png'):
    """
    Plot distributions of Recency, Frequency, and Monetary to show skewness.
    """
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    
    sns.histplot(rfm['Recency'], kde=True, ax=axes[0], color='skyblue')
    axes[0].set_title('Recency Distribution')
    
    sns.histplot(rfm['Frequency'], kde=True, ax=axes[1], color='salmon')
    axes[1].set_title('Frequency Distribution')
    
    sns.histplot(rfm['Monetary'], kde=True, ax=axes[2], color='green')
    axes[2].set_title('Monetary Distribution')
    
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print(f"RFM Distributions Plot Saved to {save_path} ✔")

def plot_clv_distribution(rfm, save_path='./reports/figures/clv_distribution.png'):
    """
    Plot Customer Lifetime Value distribution.
    """
    plt.figure(figsize=(10, 6))
    sns.histplot(rfm['CLV'], kde=True, color='purple')
    plt.title('Customer Lifetime Value (CLV) Distribution', fontsize=15)
    plt.xlabel('Estimated CLV')
    plt.ylabel('Frequency')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print(f"CLV Distribution Plot Saved to {save_path} ✔")
