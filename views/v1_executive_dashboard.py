import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from components.ui_elements import kpi_card, section_header, animated_progress
from components.charts import apply_custom_theme, create_indicator
from config import THEMES

def render():
    section_header("Executive Dashboard", "High-level overview of customer segments and business KPIs.")
    
    df = st.session_state.get('df_raw')
    df_clustered = st.session_state.get('df_clustered')
    
    if df is None or df_clustered is None:
        st.error("Data not loaded.")
        return
        
    theme_name = st.session_state.get('theme', 'Dark')
    PLOTLY_THEME = THEMES[theme_name]['plotly']
    COLORS = THEMES[theme_name]['colors']
        
    # KPI Row
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        kpi_card("Total Customers", f"{len(df):,}", "👥", "Active this year", "+12.5%", bg_color="#4ade80", text_color="#111827")
    with col2:
        kpi_card("Total Clusters", f"{st.session_state['n_clusters']}", "🧩", "Segmentation Engine", "Optimal", bg_color="#38bdf8", text_color="#111827")
    with col3:
        avg_spend = df['Total_Spend'].mean()
        kpi_card("Avg Spending", f"${avg_spend:.2f}", "💳", "Per customer lifetime", "+5.2%", bg_color="#f87171", text_color="#111827")
    with col4:
        avg_income = df['Income'].mean()
        kpi_card("Avg Income", f"${avg_income:,.0f}", "📈", "Annual customer income", "-1.1%", bg_color="#facc15", text_color="#111827")
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Main Charts Row
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown(f'<h3 style="color: {COLORS["text_title"]}; margin-bottom: 20px;">Revenue by Cluster</h3>', unsafe_allow_html=True)
        cluster_spend = df_clustered.groupby('Cluster')['Total_Spend'].sum().reset_index()
        cluster_spend['Cluster'] = cluster_spend['Cluster'].astype(str)
        cluster_spend['Cluster Name'] = "Segment " + cluster_spend['Cluster']
        
        fig = px.bar(cluster_spend, x='Cluster Name', y='Total_Spend', text='Total_Spend',
                     color='Cluster', color_discrete_sequence=PLOTLY_THEME['layout']['colorway'])
        fig.update_traces(texttemplate='$%{text:.2s}', textposition='outside')
        fig = apply_custom_theme(fig, PLOTLY_THEME["layout"])
        fig.update_layout(height=350, showlegend=False, margin=dict(l=0, r=0, t=0, b=0))
        st.plotly_chart(fig, use_container_width=True, theme=None)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown(f'<h3 style="color: {COLORS["text_title"]}; margin-bottom: 20px;">Customer Retention</h3>', unsafe_allow_html=True)
        
        # Simulated retention progress
        animated_progress("Premium Members", 45, color=COLORS["primary"])
        animated_progress("Standard Members", 30, color=COLORS["secondary"])
        animated_progress("At Risk", 15, color=COLORS["warning"])
        animated_progress("Churned", 10, color=COLORS["danger"])
        
        st.markdown("<br>", unsafe_allow_html=True)
        retention_rate = 85.5
        kpi_card(
            "Overall Health", 
            f"{retention_rate}%", 
            "❤️", 
            "Customer Retention Rate", 
            "+2.5%"
        )
        st.markdown('</div>', unsafe_allow_html=True)
