import streamlit as st
import pandas as pd
from io import BytesIO
from components.ui_elements import section_header
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

def generate_pdf_report(df_clustered):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    
    # Title
    c.setFont("Helvetica-Bold", 24)
    c.drawString(50, height - 80, "SmartCart Customer Segmentation Report")
    
    # Overview
    c.setFont("Helvetica", 14)
    c.drawString(50, height - 120, f"Total Customers Analyzed: {len(df_clustered)}")
    c.drawString(50, height - 140, f"Total Segments Identified: {df_clustered['Cluster'].nunique()}")
    
    # Cluster Summaries
    y_pos = height - 180
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y_pos, "Segment Summaries:")
    y_pos -= 30
    
    c.setFont("Helvetica", 12)
    cluster_means = df_clustered.groupby('Cluster')[['Income', 'Total_Spend', 'Age']].mean()
    
    for i, row in cluster_means.iterrows():
        c.drawString(70, y_pos, f"Segment {i}: Avg Income: ${row['Income']:,.0f} | Avg Spend: ${row['Total_Spend']:,.0f} | Avg Age: {row['Age']:.0f}")
        y_pos -= 20
        if y_pos < 100:
            c.showPage()
            y_pos = height - 50
            
    c.save()
    buffer.seek(0)
    return buffer

def render():
    section_header("Segment Report Generator", "Export detailed analytics and management reports.")
    
    df_clustered = st.session_state.get('df_clustered')
    if df_clustered is None:
        return
        
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### Generate PDF Executive Summary")
    st.markdown("Download a comprehensive PDF report containing segment profiles, key metrics, and strategic recommendations.")
    
    if st.button("Generate PDF Report"):
        with st.spinner("Compiling report..."):
            pdf_buffer = generate_pdf_report(df_clustered)
            st.success("Report generated successfully!")
            
            st.download_button(
                label="📥 Download PDF",
                data=pdf_buffer,
                file_name="SmartCart_Segmentation_Report.pdf",
                mime="application/pdf"
            )
            
    st.markdown("<hr style='border-color: rgba(255,255,255,0.1);'>", unsafe_allow_html=True)
    
    st.markdown("### Export Clustered Dataset")
    st.markdown("Export the raw data augmented with cluster assignments and PCA/t-SNE components for external use.")
    
    csv = df_clustered.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download CSV",
        data=csv,
        file_name='smartcart_clustered_data.csv',
        mime='text/csv',
    )
    
    st.markdown('</div>', unsafe_allow_html=True)
