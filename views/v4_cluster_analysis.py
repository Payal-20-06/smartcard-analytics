import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from components.ui_elements import section_header
from components.charts import apply_custom_theme
from config import THEMES

def render():
    section_header("Cluster Analysis", "Deep dive into segment characteristics and profiles.")
    
    df_clustered = st.session_state.get('df_clustered')
    if df_clustered is None:
        st.error("Clustering model not trained. Please check data loading.")
        return
        
    theme_name = st.session_state.get('theme', 'Dark')
    PLOTLY_THEME = THEMES[theme_name]['plotly']
    COLORS = THEMES[theme_name]['colors']
        
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown(f'<h4 style="color: {COLORS["text_title"]};">Segment Selection</h4>', unsafe_allow_html=True)
    cluster_options = ["All Segments"] + [f"Segment {i}" for i in sorted(df_clustered['Cluster'].unique())]
    selected_segment_str = st.radio("Focus on:", cluster_options, horizontal=True, label_visibility="collapsed")
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown(f'<h4 style="color: {COLORS["text_title"]};">Segment Distribution</h4>', unsafe_allow_html=True)
        cluster_counts = df_clustered['Cluster'].value_counts().reset_index()
        cluster_counts.columns = ['Cluster', 'Count']
        cluster_counts['Cluster Name'] = "Segment " + cluster_counts['Cluster'].astype(str)
        
        fig_donut = px.pie(cluster_counts, values='Count', names='Cluster Name', hole=0.7,
                           color_discrete_sequence=PLOTLY_THEME['layout']['colorway'])
        fig_donut.update_traces(textinfo='percent+label', textposition='inside', insidetextorientation='horizontal')
        fig_donut = apply_custom_theme(fig_donut, PLOTLY_THEME["layout"])
        fig_donut.update_layout(height=400, showlegend=False, margin=dict(t=10, b=10, l=10, r=10))
        st.plotly_chart(fig_donut, use_container_width=True, theme=None)
        
    with col2:
        st.markdown(f'<h4 style="color: {COLORS["text_title"]};">Radar Chart Profiles</h4>', unsafe_allow_html=True)
        
        # Calculate cluster means
        features_for_radar = ['Age', 'Income', 'Total_Spend', 'Total_Purchases', 'NumWebVisitsMonth']
        cluster_means = df_clustered.groupby('Cluster')[features_for_radar].mean().reset_index()
        
        # Normalize for radar chart
        normalized_means = cluster_means.copy()
        for col in features_for_radar:
            max_val = normalized_means[col].max()
            min_val = normalized_means[col].min()
            if max_val != min_val:
                normalized_means[col] = (normalized_means[col] - min_val) / (max_val - min_val)
                
        fig_radar = go.Figure()
        for i, row in normalized_means.iterrows():
            cluster_name = f'Segment {int(row["Cluster"])}'
            
            # Opacity logic for selection
            trace_opacity = 0.8
            if selected_segment_str != "All Segments" and cluster_name != selected_segment_str:
                trace_opacity = 0.1
                
            fig_radar.add_trace(go.Scatterpolar(
                r=row[features_for_radar].values.tolist() + [row[features_for_radar].values.tolist()[0]],
                theta=features_for_radar + [features_for_radar[0]],
                fill='toself',
                name=cluster_name,
                line_color=PLOTLY_THEME['layout']['colorway'][i % len(PLOTLY_THEME['layout']['colorway'])],
                opacity=trace_opacity
            ))
            
        fig_radar = apply_custom_theme(fig_radar, PLOTLY_THEME["layout"])
        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 1], gridcolor=COLORS["grid_color"]),
                angularaxis=dict(gridcolor=COLORS["grid_color"], linecolor=COLORS["grid_color"])
            ),
            showlegend=True,
            margin=dict(t=40, b=40, l=40, r=40)
        )
        st.plotly_chart(fig_radar, use_container_width=True, theme=None)
        
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown(f'<h4 style="color: {COLORS["text_title"]};">Cluster Characteristics Overview</h4>', unsafe_allow_html=True)
    
    display_df = cluster_means
    if selected_segment_str != "All Segments":
        seg_id = int(selected_segment_str.split(" ")[1])
        display_df = cluster_means[cluster_means['Cluster'] == seg_id]
        
    st.dataframe(display_df.style.background_gradient(cmap='Purples', axis=0).format("{:.2f}"), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
