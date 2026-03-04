import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

def rfm_scoring(rfm):

    # Rank values to avoid duplicate bin edge problems
    rfm['R_score'] = pd.qcut(
        rfm['Recency'].rank(method='first'),
        4,
        labels=[4,3,2,1]
    )

    rfm['F_score'] = pd.qcut(
        rfm['Frequency'].rank(method='first'),
        4,
        labels=[1,2,3,4]
    )

    rfm['M_score'] = pd.qcut(
        rfm['Monetary'].rank(method='first'),
        4,
        labels=[1,2,3,4]
    )

    rfm['RFM_Score'] = (
        rfm['R_score'].astype(str) +
        rfm['F_score'].astype(str) +
        rfm['M_score'].astype(str)
    )

    return rfm

def segment_customers(rfm):

    rfm[['R_score','F_score','M_score']] = rfm[['R_score','F_score','M_score']].astype(int)
    def segment(row):
        # Best customers: perfect scores
        if row['R_score'] == 4 and row['F_score'] == 4 and row['M_score'] == 4:
            return 'Best Customers'
        
        # At Risk: low recency but high spending → haven’t bought recently but still valuable
        elif row['R_score'] <= 2 and row['M_score'] >= 3:
            return 'At Risk'
        
        # Lost: low frequency and low spending
        elif row['F_score'] <= 2 and row['M_score'] <= 2:
            return 'Lost Customers'
        
        # Loyal: high frequency & high monetary, bought recently enough
        elif row['F_score'] >= 3 and row['M_score'] >= 3:
            return 'Loyal Customers'
        
        # Everything else
        else:
            return 'Others'

    rfm['Segment'] = rfm.apply(segment, axis=1)
    return rfm

def kmeans_clustering(rfm, n_clusters=4):
    """
    Perform K-Means clustering on RFM data.
    """
    # 1. Scale data
    features = ['Recency', 'Frequency', 'Monetary']
    scaler = StandardScaler()
    rfm_scaled = scaler.fit_transform(rfm[features])
    
    # 2. Fit K-Means
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    rfm['Cluster'] = kmeans.fit_predict(rfm_scaled)
    
    return rfm, kmeans