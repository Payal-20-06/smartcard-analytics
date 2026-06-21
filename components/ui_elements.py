import streamlit as st

def kpi_card(title, value, icon, description="", delta=None, bg_color=None, text_color=None):
    """
    Renders a premium KPI card, optionally with a solid background color.
    """
    delta_html = ""
    if delta:
        d_color = text_color if text_color else ("#00E676" if "+" in str(delta) else "#FF3D00")
        delta_html = f'<div style="color: {d_color}; font-size: 0.85rem; margin-top: 5px; opacity: 0.8;">{delta}</div>'
        
    card_style = f'background-color: {bg_color}; color: {text_color}; border: none;' if bg_color else ''
    title_style = f'color: {text_color}; opacity: 0.8;' if text_color else 'color: var(--text-muted, #8A8D93);'
    val_style = f'color: {text_color};' if text_color else 'color: var(--text-title, inherit);'
    desc_style = f'color: {text_color}; opacity: 0.8;' if text_color else 'color: var(--text-muted, #8A8D93);'
        
    html = f"""
    <div class="glass-card" style="{card_style}">
        <div style="display: flex; justify-content: space-between; align-items: center;">
            <div class="metric-label" style="{title_style}">{title}</div>
            <div style="font-size: 1.5rem; {title_style}">{icon}</div>
        </div>
        <div class="metric-value" style="{val_style}">{value}</div>
        <div style="font-size: 0.8rem; margin-top: 5px; {desc_style}">{description}</div>
        {delta_html}
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

def section_header(title, subtitle=""):
    """
    Renders a gradient section header.
    """
    st.markdown(f'<h2 class="gradient-text">{title}</h2>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<p style="color: var(--text-muted, #8A8D93); margin-bottom: 24px;">{subtitle}</p>', unsafe_allow_html=True)

def animated_progress(label, value, max_value=100, color="#8A2BE2"):
    """
    Renders a custom progress bar.
    """
    percentage = int((value / max_value) * 100)
    html = f"""
    <div style="margin-bottom: 15px;">
        <div style="display: flex; justify-content: space-between; margin-bottom: 5px;">
            <span style="font-size: 0.9rem; color: var(--text-main, #E0E0E0);">{label}</span>
            <span style="font-size: 0.9rem; color: var(--text-main, #E0E0E0); font-weight: bold;">{percentage}%</span>
        </div>
        <div style="width: 100%; background-color: rgba(128,128,128,0.2); border-radius: 8px; height: 8px;">
            <div style="width: {percentage}%; background: {color}; height: 8px; border-radius: 8px; transition: width 1s ease-in-out;"></div>
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)
