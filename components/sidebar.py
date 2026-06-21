import streamlit as st
from streamlit_option_menu import option_menu
from config import THEMES

def render_sidebar():
    """
    Renders the professional sidebar navigation using streamlit-option-menu.
    Returns the selected option.
    """
    with st.sidebar:
        st.markdown(f'<h1 class="gradient-text" style="text-align: center; margin-bottom: 30px;">SmartCart AI</h1>', unsafe_allow_html=True)
        
        # Theme Selector
        if 'theme' not in st.session_state:
            st.session_state['theme'] = 'Dark'
        st.selectbox("Select Theme", ["Dark", "Light", "Default"], key="theme")
        st.markdown("---")
        
        theme_name = st.session_state.get('theme', 'Dark')
        COLORS = THEMES[theme_name]['colors']
        
        selected = option_menu(
            menu_title="Main Navigation",
            options=[
                "Executive Dashboard", 
                "Data Explorer", 
                "Exploratory Analysis", 
                "Cluster Analysis", 
                "Advanced Visualizations",
                "Customer Intelligence",
                "AI Cluster Insights",
                "Report Generator",
                "Admin Analytics"
            ],
            icons=[
                "house", 
                "table", 
                "bar-chart-line", 
                "pie-chart", 
                "box",
                "person-badge",
                "lightbulb",
                "file-earmark-pdf",
                "gear"
            ],
            menu_icon="cast",
            default_index=0,
            styles={
                "container": {"padding": "0!important", "background-color": "#1A1C23"},
                "icon": {"color": "#8A8D93", "font-size": "18px"}, 
                "nav-link": {
                    "font-size": "15px", 
                    "text-align": "left", 
                    "margin": "5px 0px 5px 15px", 
                    "padding-left": "15px",
                    "color": "#8A8D93", 
                    "--hover-color": "rgba(255, 255, 255, 0.05)"
                },
                "nav-link-selected": {
                    "background-color": COLORS['background'], 
                    "color": COLORS['text_title'], 
                    "border-radius": "30px 0px 0px 30px", 
                    "font-weight": "bold",
                    "margin": "5px 0px 5px 15px",
                    "box-shadow": "none"
                },
                "menu-title": {"color": "#8A8D93", "font-size": "12px", "text-transform": "uppercase", "letter-spacing": "1px", "margin-bottom": "10px", "padding-left": "15px"}
            }
        )
        
        st.markdown("---")
        st.markdown(
            '<div style="text-align: center; color: #8A8D93; font-size: 12px;">'
            'v2.0.0 Enterprise Edition<br>'
            '© 2026 SmartCart Inc.'
            '</div>', 
            unsafe_allow_html=True
        )
        
        return selected
