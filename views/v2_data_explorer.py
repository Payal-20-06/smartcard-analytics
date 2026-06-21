import streamlit as st
import pandas as pd
from components.ui_elements import section_header
from config import THEMES

def render():
    section_header("Data Explorer", "Filter, search, and export the customer dataset.")
    
    df = st.session_state.get('df_raw')
    if df is None:
        st.error("Data not loaded.")
        return
        
    theme_name = st.session_state.get('theme', 'Dark')
    COLORS = THEMES[theme_name]['colors']
        
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    
    # Filters
    st.markdown(f'<h4 style="color: {COLORS["text_title"]}; margin-bottom: 15px;">Smart Filters</h4>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    
    with col1:
        min_age, max_age = int(df['Age'].min()), int(df['Age'].max())
        age_filter = st.slider("Age Range", min_age, max_age, (min_age, max_age))
        
    with col2:
        min_inc, max_inc = int(df['Income'].min()), int(df['Income'].max())
        inc_filter = st.slider("Income Range", min_inc, max_inc, (min_inc, max_inc), step=1000)
        
    with col3:
        education = st.multiselect("Education Level", options=df['Education_Level'].unique(), default=df['Education_Level'].unique())
        
    # Apply filters
    filtered_df = df[
        (df['Age'] >= age_filter[0]) & (df['Age'] <= age_filter[1]) &
        (df['Income'] >= inc_filter[0]) & (df['Income'] <= inc_filter[1]) &
        (df['Education_Level'].isin(education))
    ]
    
    st.markdown(f'<p style="color: {COLORS["success"]}; margin-top: 10px;">Showing {len(filtered_df)} out of {len(df)} customers.</p>', unsafe_allow_html=True)
    
    # Dataframe
    st.dataframe(filtered_df, use_container_width=True, height=400)
    
    # Export
    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Filtered Data as CSV",
        data=csv,
        file_name='smartcart_filtered_customers.csv',
        mime='text/csv',
    )
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Data Quality Stats
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown(f'<h4 style="color: {COLORS["text_title"]};">Missing Values Analysis</h4>', unsafe_allow_html=True)
        missing = df.isnull().sum()
        missing = missing[missing > 0]
        if missing.empty:
            st.success("No missing values found in the dataset.")
        else:
            st.write(missing)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown(f'<h4 style="color: {COLORS["text_title"]};">Feature Statistics</h4>', unsafe_allow_html=True)
        st.dataframe(df.describe().T[['mean', 'min', 'max', 'std']].style.format("{:.2f}"), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
