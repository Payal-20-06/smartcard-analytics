import pandas as pd
import numpy as np
from pathlib import Path
import streamlit as st

# Get the directory where this script is located
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "smartcart_customers.csv"

@st.cache_data(show_spinner=False)
def load_and_preprocess_data():
    """
    Loads the customer dataset and performs necessary feature engineering and cleaning.
    Cached to improve performance.
    """
    try:
        df = pd.read_csv(DATA_FILE)
    except FileNotFoundError:
        try:
            df = pd.read_csv("smartcart_customers.csv")
        except FileNotFoundError:
            st.error("Data file 'smartcart_customers.csv' not found. Please ensure it is in the project root.")
            return pd.DataFrame()
            
    # Clean data
    df['Income'] = df['Income'].fillna(df['Income'].median())
    
    # Feature Engineering
    df['Age'] = 2015 - df['Year_Birth']
    df = df[df['Age'] < 100].reset_index(drop=True)
    
    spend_cols = ['MntWines', 'MntFruits', 'MntMeatProducts', 'MntFishProducts', 'MntSweetProducts', 'MntGoldProds']
    df['Total_Spend'] = df[spend_cols].sum(axis=1)
    
    df['Total_Children'] = df['Kidhome'] + df['Teenhome']
    
    purchases_cols = ['NumWebPurchases', 'NumCatalogPurchases', 'NumStorePurchases']
    df['Total_Purchases'] = df[purchases_cols].sum(axis=1)
    
    df['Living_With'] = df['Marital_Status'].replace({
        'Married': 'Partner', 
        'Together': 'Partner', 
        'Absurd': 'Alone', 
        'Widow': 'Alone', 
        'YOLO': 'Alone', 
        'Divorced': 'Alone', 
        'Single': 'Alone'
    })
    
    df['Education_Level'] = df['Education'].replace({
        'Basic': 'Undergraduate', 
        '2n Cycle': 'Undergraduate', 
        'Graduation': 'Graduate', 
        'Master': 'Postgraduate', 
        'PhD': 'Postgraduate'
    })
    
    df['Dt_Customer'] = pd.to_datetime(df['Dt_Customer'], format="%d-%m-%Y", errors='coerce')
    max_date = df['Dt_Customer'].max()
    df['Customer_Days'] = (max_date - df['Dt_Customer']).dt.days

    df = df[df['Income'] < 600000].reset_index(drop=True)
    
    return df
