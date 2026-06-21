import streamlit as st
import plotly.express as px
from components.ui_elements import section_header
from components.charts import apply_custom_theme
from config import THEMES

def render():
    section_header("Advanced Visualizations", "High-dimensional data mapping and interactive spatial analysis.")
    
    df_clustered = st.session_state.get('df_clustered')
    if df_clustered is None:
        return
        
    theme_name = st.session_state.get('theme', 'Dark')
    PLOTLY_THEME = THEMES[theme_name]['plotly']
    COLORS = THEMES[theme_name]['colors']
        
    df_clustered['Cluster_Str'] = "Segment " + df_clustered['Cluster'].astype(str)
        
    tab1, tab2, tab3 = st.tabs(["3D Cluster Explorer", "t-SNE Projection", "PCA Components"])
    
    with tab1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown(f'<h4 style="color: {COLORS["text_title"]};">Interactive 3D Scatter</h4>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        available_cols = ['Age', 'Income', 'Total_Spend', 'Customer_Days', 'Total_Purchases']
        with col1:
            x_axis = st.selectbox("X-Axis", available_cols, index=1)
        with col2:
            y_axis = st.selectbox("Y-Axis", available_cols, index=2)
        with col3:
            z_axis = st.selectbox("Z-Axis", available_cols, index=0)
            
        fig_3d = px.scatter_3d(
            df_clustered, x=x_axis, y=y_axis, z=z_axis,
            color='Cluster_Str', size='Total_Spend', hover_name='Education_Level',
            color_discrete_sequence=PLOTLY_THEME['layout']['colorway'],
            opacity=0.7
        )
        
        fig_3d = apply_custom_theme(fig_3d, PLOTLY_THEME["layout"])
        fig_3d.update_layout(
            scene=dict(
                xaxis=dict(backgroundcolor="rgba(0,0,0,0)", gridcolor="rgba(255,255,255,0.1)", showbackground=False),
                yaxis=dict(backgroundcolor="rgba(0,0,0,0)", gridcolor="rgba(255,255,255,0.1)", showbackground=False),
                zaxis=dict(backgroundcolor="rgba(0,0,0,0)", gridcolor="rgba(255,255,255,0.1)", showbackground=False)
            ),
            height=700, margin=dict(l=0, r=0, b=0, t=0)
        )
        st.plotly_chart(fig_3d, use_container_width=True, theme=None)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with tab2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown(f'<h4 style="color: {COLORS["text_title"]};">t-SNE Dimensionality Reduction</h4>', unsafe_allow_html=True)
        st.markdown("<p style='color: #8A8D93;'>t-SNE is a non-linear technique well-suited for embedding high-dimensional data for visualization in a low-dimensional space.</p>", unsafe_allow_html=True)
        
        if 'TSNE1' in df_clustered.columns:
            fig_tsne = px.scatter(
                df_clustered, x='TSNE1', y='TSNE2', color='Cluster_Str',
                hover_data=['Income', 'Age', 'Total_Spend'],
                color_discrete_sequence=PLOTLY_THEME['layout']['colorway']
            )
            fig_tsne = apply_custom_theme(fig_tsne, PLOTLY_THEME["layout"])
            fig_tsne.update_traces(marker=dict(size=8, opacity=0.8, line=dict(width=1, color='rgba(255,255,255,0.1)')))
            fig_tsne.update_layout(height=600)
            st.plotly_chart(fig_tsne, use_container_width=True, theme=None)
        else:
            st.warning("t-SNE components not found in data.")
            
        st.markdown('</div>', unsafe_allow_html=True)
        
    with tab3:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown(f'<h4 style="color: {COLORS["text_title"]};">Principal Component Analysis (PCA)</h4>', unsafe_allow_html=True)
        
        fig_pca = px.scatter(
            df_clustered, x='PCA1', y='PCA2', color='Cluster_Str',
            hover_data=['Income', 'Age', 'Total_Spend'],
            color_discrete_sequence=PLOTLY_THEME['layout']['colorway']
        )
        fig_pca = apply_custom_theme(fig_pca, PLOTLY_THEME["layout"])
        fig_pca.update_traces(marker=dict(size=8, opacity=0.8, line=dict(width=1, color='rgba(255,255,255,0.1)')))
        fig_pca.update_layout(height=600)
        st.plotly_chart(fig_pca, use_container_width=True, theme=None)
        
        st.markdown('</div>', unsafe_allow_html=True)
