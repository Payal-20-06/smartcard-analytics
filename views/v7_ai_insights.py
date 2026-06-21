import streamlit as st
import pandas as pd
from components.ui_elements import section_header
from config import COLORS

def render():
    section_header("AI Cluster Insights", "Automated interpretation and business strategies for each segment.")
    
    df_clustered = st.session_state.get('df_clustered')
    if df_clustered is None:
        return
        
    cluster_means = df_clustered.groupby('Cluster')[['Income', 'Total_Spend', 'Age', 'Total_Purchases']].mean()
    overall_mean = df_clustered[['Income', 'Total_Spend', 'Age', 'Total_Purchases']].mean()
    
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    
    tabs = st.tabs([f"Segment {i}" for i in range(st.session_state['n_clusters'])])
    
    for i, tab in enumerate(tabs):
        with tab:
            st.markdown(f'<h3 style="color: {COLORS["secondary"]};">Segment {i} Intelligence</h3>', unsafe_allow_html=True)
            
            # Simple AI interpretation logic
            c_mean = cluster_means.loc[i]
            
            spend_profile = "High Spenders" if c_mean['Total_Spend'] > overall_mean['Total_Spend'] else "Budget Conscious"
            income_profile = "High Income" if c_mean['Income'] > overall_mean['Income'] else "Lower Income"
            age_profile = "Older Demographic" if c_mean['Age'] > overall_mean['Age'] else "Younger Demographic"
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### Characteristics")
                st.markdown(f"""
                - **Profile:** {spend_profile}, {income_profile}, {age_profile}
                - **Avg Income:** ${c_mean['Income']:,.0f}
                - **Avg Spend:** ${c_mean['Total_Spend']:,.0f}
                - **Avg Age:** {c_mean['Age']:.0f} years
                """)
                
            with col2:
                st.markdown("#### Recommended Actions")
                if spend_profile == "High Spenders":
                    st.success("Upsell premium products. Invite to exclusive VIP events.")
                else:
                    st.warning("Focus on value bundles and heavy discounting to drive volume.")
                    
                if age_profile == "Younger Demographic":
                    st.info("Utilize social media marketing and influencer campaigns.")
                else:
                    st.info("Focus on traditional marketing, email newsletters, and catalog mailers.")
                    
    st.markdown('</div>', unsafe_allow_html=True)
