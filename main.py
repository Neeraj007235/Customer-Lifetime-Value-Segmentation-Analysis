from src.data_cleaning import load_data, clean_data
from src.rfm_analysis import calculate_rfm
from src.segmentation import rfm_scoring, segment_customers, kmeans_clustering
from src.visualization import (
    plot_revenue_trend, plot_top_countries, plot_segment_distribution, 
    plot_rfm_clusters, plot_top_products, plot_distributions, plot_clv_distribution
)
import pandas as pd
import numpy as np


def calculate_business_kpis(df, rfm):
    """
    Calculate high-level Business KPIs.
    """
    total_revenue = df['TotalPrice'].sum()
    total_customers = rfm.shape[0]
    avg_order_value = total_revenue / df['Invoice'].nunique()
    
    # Repeat Purchase Rate
    customer_purchase_counts = df.groupby('Customer ID')['Invoice'].nunique()
    repeat_customers = (customer_purchase_counts > 1).sum()
    repeat_purchase_rate = (repeat_customers / total_customers) * 100
    
    # Top 20% Customers Revenue Contribution
    top_20_percent_cutoff = int(len(rfm) * 0.2)
    top_20_revenue = (
        rfm.sort_values('Monetary', ascending=False)
           .head(top_20_percent_cutoff)['Monetary']
           .sum()
    )
    top_20_revenue_pct = (top_20_revenue / total_revenue) * 100
    
    # Average CLV
    avg_clv = rfm['CLV'].mean()
    
    return {
        "Total Revenue": f"£{total_revenue:,.2f}",
        "Total Customers": f"{total_customers:,}",
        "Average Order Value": f"£{avg_order_value:,.2f}",
        "Repeat Purchase Rate": f"{repeat_purchase_rate:.2f}%",
        "Top 20% Revenue Contribution": f"{top_20_revenue_pct:.2f}%",
        "Average Customer CLV": f"£{avg_clv:,.2f}"
    }


def print_business_summary(kpis, rfm):
    """
    Print a structured business KPI dashboard in the console.
    """
    print("\n" + "=" * 50)
    print("BUSINESS KPI DASHBOARD")
    print("=" * 50)
    
    for kpi, value in kpis.items():
        print(f"{kpi:30}: {value}")
    
    print("=" * 50)
    print("\nREVENUE CONTRIBUTION BY SEGMENT")
    print("=" * 50)

    segment_revenue = rfm.groupby('Segment')['Monetary'].sum()
    segment_revenue_pct = (
        segment_revenue / segment_revenue.sum() * 100
    ).sort_values(ascending=False)

    for segment, pct in segment_revenue_pct.items():
        print(f"{segment:30}: {pct:.2f}%")
    
    print("=" * 50)


def main():
    print("Starting Customer Segmentation Pipeline...")

    # Phase 1: Load and Clean Data
    raw_data_path = "./data/raw/online_retail_II.csv"
    df = load_data(raw_data_path)
    df = clean_data(df)
    df.to_csv("./data/processed/cleaned_data.csv", index=False)
    print("Phase 1 Completed: Data Cleaning")

    # Phase 2: Exploratory Data Analysis
    print("Phase 2: Generating EDA Visualizations...")
    plot_revenue_trend(df)
    plot_top_countries(df)
    plot_top_products(df)
    print("Phase 2 Completed")

    # Phase 3: RFM Analysis (including CLV)
    rfm = calculate_rfm(df)
    print("Phase 3 Completed: RFM & CLV Calculation")

    # Phase 4: Manual Customer Segmentation
    rfm = rfm_scoring(rfm)
    rfm = segment_customers(rfm)
    print("Phase 4 Completed: Manual Segmentation")

    # Phase 5: Statistical Insights & Advanced Visualization
    print("Phase 5: Generating Statistical and CLV Visualizations...")
    plot_distributions(rfm)
    plot_clv_distribution(rfm)
    plot_segment_distribution(rfm)
    print("Phase 5 Completed")

    # Phase 6: K-Means Clustering
    print("Phase 6: Running K-Means Clustering...")
    rfm, kmeans_model = kmeans_clustering(rfm, n_clusters=4)
    plot_rfm_clusters(rfm)

    # Save Final Segmented Data
    rfm.reset_index(inplace=True)  # Makes 'Customer ID' a regular column
    rfm.to_csv("./data/processed/segmented_customers.csv", index=False)
    print("Phase 6 Completed: K-Means Clustering")

    # Phase 7: Business KPIs & Summary
    kpis = calculate_business_kpis(df, rfm)
    print_business_summary(kpis, rfm)

    print("\nPipeline Finished Successfully")
    print(f"Final Dataset Shape: {rfm.shape}")


if __name__ == "__main__":
    main()