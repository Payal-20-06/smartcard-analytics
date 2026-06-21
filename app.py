import streamlit as st
import pandas as pd
from pathlib import Path
import time

# --- 1. Page Configuration ---
st.set_page_config(
    page_title="SmartCart AI | Enterprise Analytics",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. Load Custom CSS & Theme ---
def load_css():
    from config import THEMES
    theme_name = st.session_state.get('theme', 'Dark')
    colors = THEMES[theme_name]['colors']
    
    css_path = Path(__file__).parent / "style.css"
    try:
        with open(css_path) as f:
            base_css = f.read()
            
        dynamic_css = f"""
        <style>
        :root {{
            --bg-color: {colors['background']};
            --card-bg: {colors['card_bg']};
            --card-border: {colors['card_border']};
            --text-main: {colors['text_main']};
            --primary: {colors['primary']};
            --secondary: {colors['secondary']};
            --accent-1: {colors['accent_1']};
        }}
        {base_css}
        </style>
        """
        st.markdown(dynamic_css, unsafe_allow_html=True)
    except Exception as e:
        st.warning(f"Could not load custom CSS: {e}")

# Initialize Session State Variables
if 'theme' not in st.session_state:
    st.session_state['theme'] = 'Dark'

load_css()

# --- 3. Data Loading & Session State ---
from data.data_processing import load_and_preprocess_data
from data.ml_clustering import perform_clustering
from components.sidebar import render_sidebar

# Data Session State
if 'data_loaded' not in st.session_state:
    st.session_state['data_loaded'] = False
    
if 'n_clusters' not in st.session_state:
    st.session_state['n_clusters'] = 4

@st.cache_resource
def get_system_data(n_clusters):
    df = load_and_preprocess_data()
    if df.empty:
        return None, None, None, None, None, None
    df_clustered, kmeans_model, scaler, pca_model, X_scaled, tsne = perform_clustering(df, n_clusters=n_clusters)
    return df, df_clustered, kmeans_model, scaler, pca_model, X_scaled, tsne

with st.spinner("Initializing AI Engine & Loading Data..."):
    # Simulated loading time for premium feel on first load
    if not st.session_state['data_loaded']:
        time.sleep(1.5)
        st.session_state['data_loaded'] = True
        
    data_outputs = get_system_data(st.session_state['n_clusters'])
    
    if data_outputs[0] is not None:
        st.session_state['df_raw'] = data_outputs[0]
        st.session_state['df_clustered'] = data_outputs[1]
        st.session_state['kmeans'] = data_outputs[2]
        st.session_state['scaler'] = data_outputs[3]
        st.session_state['pca'] = data_outputs[4]
        st.session_state['X_scaled'] = data_outputs[5]
        st.session_state['tsne'] = data_outputs[6]

# --- 4. Sidebar Navigation ---
selected_view = render_sidebar()

# --- 5. Dynamic Routing ---
try:
    if selected_view == "Executive Dashboard":
        from views import v1_executive_dashboard
        v1_executive_dashboard.render()
    elif selected_view == "Data Explorer":
        from views import v2_data_explorer
        v2_data_explorer.render()
    elif selected_view == "Exploratory Analysis":
        from views import v3_eda
        v3_eda.render()
    elif selected_view == "Cluster Analysis":
        from views import v4_cluster_analysis
        v4_cluster_analysis.render()
    elif selected_view == "Advanced Visualizations":
        from views import v5_advanced_viz
        v5_advanced_viz.render()
    elif selected_view == "Customer Intelligence":
        from views import v6_customer_intelligence
        v6_customer_intelligence.render()
    elif selected_view == "AI Cluster Insights":
        from views import v7_ai_insights
        v7_ai_insights.render()
    elif selected_view == "Report Generator":
        from views import v8_report_generator
        v8_report_generator.render()
    elif selected_view == "Admin Analytics":
        from views import v9_admin_analytics
        v9_admin_analytics.render()
except Exception as e:
    st.error(f"Error loading view '{selected_view}': {e}")
    st.info("The application modules are currently being generated and restructured.")

