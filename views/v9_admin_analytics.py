import streamlit as st
import plotly.express as px
from components.ui_elements import section_header
from data.ml_clustering import calculate_elbow_data
from components.charts import apply_custom_theme
from config import THEMES

def render():
    section_header("Admin Analytics", "Model diagnostics, performance metrics, and system configuration.")
    
    df = st.session_state.get('df_raw')
    kmeans_model = st.session_state.get('kmeans')
    
    if df is None or kmeans_model is None:
        return
        
    theme_name = st.session_state.get('theme', 'Dark')
    PLOTLY_THEME = THEMES[theme_name]['plotly']
    COLORS = THEMES[theme_name]['colors']
        
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown(f'<h3 style="color: {COLORS["text_title"]};">Model Configuration</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    with col1:
        current_k = st.session_state['n_clusters']
        new_k = st.number_input("Number of Clusters (K)", min_value=2, max_value=10, value=current_k)
        if new_k != current_k:
            if st.button("Retrain Model"):
                st.session_state['n_clusters'] = new_k
                st.session_state['data_loaded'] = False # Force reload
                st.rerun()
                
        st.markdown(f"**Current Model Inertia:** {kmeans_model.inertia_:,.0f}")
        st.markdown(f"**Iterations to Converge:** {kmeans_model.n_iter_}")
        
    with col2:
        st.markdown(f'<h4 style="color: {COLORS["text_title"]};">Elbow Method Optimization</h4>', unsafe_allow_html=True)
        with st.spinner("Calculating WCSS..."):
            k_range, wcss = calculate_elbow_data(df)
            fig = px.area(x=k_range, y=wcss, markers=True, title="Within-Cluster Sum of Squares (WCSS)", color_discrete_sequence=[COLORS['primary']])
            fig.update_traces(fillcolor=f"rgba(255, 107, 0, 0.2)", line=dict(color=COLORS['primary'], width=3))
            fig.update_xaxes(title="Number of Clusters (K)")
            fig.update_yaxes(title="WCSS")
            fig = apply_custom_theme(fig, PLOTLY_THEME["layout"])
            st.plotly_chart(fig, use_container_width=True, theme=None)
            
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown(f'<h3 style="color: {COLORS["text_title"]};">System Health</h3>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    col1.metric("Memory Usage", "Normal")
    col2.metric("Data Source", "CSV (Local)")
    col3.metric("Cache Status", "Active")
    st.markdown('</div>', unsafe_allow_html=True)
