import streamlit as st
import pandas as pd
from components.ui_elements import section_header, kpi_card
from config import COLORS

def render():
    section_header("Customer Intelligence Center", "Search and profile individual customers to uncover personalized insights.")
    
    df_clustered = st.session_state.get('df_clustered')
    if df_clustered is None:
        return
        
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    
    # Customer Search
    customer_ids = df_clustered.index.tolist()
    selected_idx = st.selectbox("Search Customer by Index / ID", customer_ids)
    
    if selected_idx is not None:
        customer_data = df_clustered.loc[selected_idx]
        cluster_id = customer_data['Cluster']
        
        st.markdown(f'<h3 style="color: {COLORS["primary"]}; margin-top: 20px;">Customer Profile: #{selected_idx}</h3>', unsafe_allow_html=True)
        st.markdown(f'<p style="color: {COLORS["secondary"]}; font-weight: bold; font-size: 1.2rem;">Belongs to Segment {cluster_id}</p>', unsafe_allow_html=True)
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Age", int(customer_data['Age']))
        with col2:
            st.metric("Income", f"${customer_data['Income']:,.2f}")
        with col3:
            st.metric("Total Spend", f"${customer_data['Total_Spend']:,.2f}")
        with col4:
            st.metric("Total Purchases", int(customer_data['Total_Purchases']))
            
        st.markdown('<hr style="border-color: rgba(255,255,255,0.1);">', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### Demographics")
            st.write(f"**Education:** {customer_data['Education_Level']}")
            st.write(f"**Living With:** {customer_data['Living_With']}")
            st.write(f"**Total Children:** {int(customer_data['Total_Children'])}")
            st.write(f"**Days as Customer:** {int(customer_data['Customer_Days'])}")
            
        with col2:
            st.markdown("#### Buying Behavior")
            st.write(f"**Web Purchases:** {int(customer_data['NumWebPurchases'])}")
            st.write(f"**Store Purchases:** {int(customer_data['NumStorePurchases'])}")
            st.write(f"**Catalog Purchases:** {int(customer_data['NumCatalogPurchases'])}")
            st.write(f"**Web Visits / Month:** {int(customer_data['NumWebVisitsMonth'])}")
            
        st.markdown('<hr style="border-color: rgba(255,255,255,0.1);">', unsafe_allow_html=True)
        st.markdown("#### Personalized AI Recommendation")
        
        # Simple rule-based recommendations
        if cluster_id == 0:
            rec = "Offer premium loyalty programs. This segment is high-spending and responds well to exclusive catalog offers."
        elif cluster_id == 1:
            rec = "Focus on discounts and bundled family products. Price sensitivity is high."
        elif cluster_id == 2:
            rec = "Promote web-based flash sales. This segment is tech-savvy and frequents the website."
        else:
            rec = "Engage with personalized email marketing to increase store visits."
            
        st.info(rec)
        
    st.markdown('</div>', unsafe_allow_html=True)
