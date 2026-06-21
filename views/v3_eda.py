import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from components.ui_elements import section_header
from components.charts import apply_custom_theme
from config import THEMES

def render():
    section_header("Exploratory Data Analysis", "Uncover patterns, distributions, and correlations in customer behavior.")
    
    df = st.session_state.get('df_raw')
    if df is None:
        return
        
    tab1, tab2, tab3 = st.tabs(["Distributions", "Correlations", "Outlier Analysis"])
    
    theme_name = st.session_state.get('theme', 'Dark')
    PLOTLY_THEME = THEMES[theme_name]['plotly']
    COLORS = THEMES[theme_name]['colors']
    
    with tab1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        col1, col2 = st.columns([1, 3])
        with col1:
            feature = st.selectbox("Select Feature to Visualize", ['Age', 'Income', 'Total_Spend', 'Customer_Days'])
            color_by = st.selectbox("Color By", ['None', 'Education_Level', 'Living_With'])
        
        with col2:
            color_col = None if color_by == 'None' else color_by
            fig = px.histogram(df, x=feature, color=color_col, marginal="box", 
                               color_discrete_sequence=PLOTLY_THEME['layout']['colorway'],
                               opacity=0.7)
            fig = apply_custom_theme(fig, PLOTLY_THEME["layout"])
            st.plotly_chart(fig, use_container_width=True, theme=None)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with tab2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown(f'<h4 style="color: {COLORS["text_title"]};">Feature Correlation Heatmap</h4>', unsafe_allow_html=True)
        numeric_df = df.select_dtypes(include=['number'])
        corr = numeric_df.corr()
        
        fig = go.Figure(data=go.Heatmap(
            z=corr.values,
            x=corr.columns,
            y=corr.columns,
            text=corr.round(2).values,
            texttemplate="%{text}",
            colorscale=COLORS['heatmap_scale'],
            zmin=-1, zmax=1
        ))
        fig = apply_custom_theme(fig, PLOTLY_THEME["layout"])
        fig.update_layout(height=600, margin=dict(l=100, b=100))
        st.plotly_chart(fig, use_container_width=True, theme=None)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with tab3:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown(f'<h4 style="color: {COLORS["text_title"]};">Outlier Detection (Boxplots)</h4>', unsafe_allow_html=True)
        
        cols_to_plot = ['Income', 'Total_Spend', 'Age', 'Total_Purchases']
        
        fig = go.Figure()
        for i, col in enumerate(cols_to_plot):
            fig.add_trace(go.Box(
                y=df[col], name=col, 
                marker_color=PLOTLY_THEME['layout']['colorway'][i % len(PLOTLY_THEME['layout']['colorway'])]
            ))
            
        fig = apply_custom_theme(fig, PLOTLY_THEME["layout"])
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True, theme=None)
        st.markdown('</div>', unsafe_allow_html=True)
