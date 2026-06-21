import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE
import warnings
import streamlit as st

warnings.filterwarnings('ignore')

def get_clustering_features(df):
    """Selects and prepares the numeric features for clustering."""
    features = [
        'Age', 'Income', 'Total_Spend', 'Total_Children', 
        'Total_Purchases', 'NumWebVisitsMonth', 'Customer_Days'
    ]
    available_features = [f for f in features if f in df.columns]
    X = df[available_features].dropna()
    return X, available_features

@st.cache_data(show_spinner=False)
def perform_clustering(df, n_clusters=4):
    """
    Performs scaling, PCA, t-SNE, and K-Means clustering.
    Cached for performance.
    """
    if df.empty:
        return df, None, None, None, None, None
        
    X_raw, features = get_clustering_features(df)
    
    # Scale
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_raw)
    
    # PCA (3 components for 3D viz)
    pca = PCA(n_components=3, random_state=42)
    pca_result = pca.fit_transform(X_scaled)
    pca_df = pd.DataFrame(pca_result, columns=['PCA1', 'PCA2', 'PCA3'])
    
    # t-SNE (2 components for 2D viz, sample data if too large to save time)
    # Streamlit caching helps, but t-SNE can be slow.
    tsne = TSNE(n_components=2, random_state=42, n_jobs=-1)
    tsne_result = tsne.fit_transform(X_scaled)
    
    # Clustering
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(X_scaled)
    
    # Combine
    df_clustered = df.loc[X_raw.index].copy()
    df_clustered['Cluster'] = clusters
    
    # Add PCA and t-SNE
    df_clustered['PCA1'] = pca_df['PCA1'].values
    df_clustered['PCA2'] = pca_df['PCA2'].values
    df_clustered['PCA3'] = pca_df['PCA3'].values
    df_clustered['TSNE1'] = tsne_result[:, 0]
    df_clustered['TSNE2'] = tsne_result[:, 1]
    
    return df_clustered, kmeans, scaler, pca, X_scaled, tsne_result

@st.cache_data(show_spinner=False)
def calculate_elbow_data(df, max_k=10):
    """Calculates WCSS for Elbow Method."""
    if df.empty:
        return [], []
    X_raw, _ = get_clustering_features(df)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_raw)
    
    wcss = []
    k_range = range(1, max_k + 1)
    for i in k_range:
        kmeans = KMeans(n_clusters=i, init='k-means++', max_iter=300, n_init=10, random_state=42)
        kmeans.fit(X_scaled)
        wcss.append(kmeans.inertia_)
        
    return list(k_range), wcss
