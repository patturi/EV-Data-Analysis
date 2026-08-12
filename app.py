import streamlit as st
import pandas as pd
from streamlit_app_updated.streamlit_app.styles import apply_custom_styles
from streamlit_app_updated.streamlit_app.overview import render_overview
from streamlit_app_updated.streamlit_app.analytics_dashboard import render_analytics_dashboard
from streamlit_app_updated.streamlit_app.business_dashboard import render_business_dashboard
from streamlit_app_updated.streamlit_app.ev_explorer import render_ev_explorer
from streamlit_app_updated.streamlit_app.icons import get_icon

from streamlit_app_updated.streamlit_app.data_loader import load_and_prepare_data

# Configure App
st.set_page_config(
    page_title="EV Market Intelligence",
    page_icon="⚡", # Streamlit built-in page icon (browser tab), can leave this or change to standard
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply Premium Design System
apply_custom_styles()

def main():
    df = load_and_prepare_data()
    b_df = df.copy() # Since data_loader computes scores inside df, we map b_df to df

    if df.empty:
        return

    # Sidebar Construction
    with st.sidebar:
        # App Branding Header
        logo_icon = get_icon("layout-dashboard", size=26, color="var(--ev-lime)")
        st.markdown(f"""
            <div style="display: flex; align-items: center; gap: 14px; margin-bottom: 2.5rem; padding: 0 8px;">
                <div style="margin-top: 2px;">{logo_icon}</div>
                <div>
                    <h1 style="margin: 0 !important; font-size: 1.45rem !important; color: white !important; font-weight: 800 !important; letter-spacing: -0.05em !important; line-height: 1 !important;">EV ANALYTICS</h1>
                    <div style="font-size: 0.70rem; color: var(--ev-primary); text-transform: uppercase; letter-spacing: 0.15em; font-weight: 700; margin-top: 4px;">Intelligence</div>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        # Navigation
        nav_options = {
            "Overview": "layout-dashboard",
            "EV Analytics": "chart-no-axes-combined",
            "Business Analysis": "briefcase-business",
            "EV Explorer": "search"
        }
        
        # Use Streamlit radio, but it will be styled by our custom CSS in styles.py to look like a premium Nav list
        selected_page = st.radio(
            "Navigation", 
            list(nav_options.keys()), 
            label_visibility="collapsed"
        )
        
        st.markdown("<hr style='border-color: rgba(148,163,184,0.1); margin: 24px 0;'>", unsafe_allow_html=True)
        
        # Filters Section
        st.markdown("<div style='font-size: 0.75rem; font-weight: 800; color: var(--ev-text-muted); text-transform: uppercase; letter-spacing: 0.12em; margin-bottom: 1.2rem; padding-left: 8px;'>Global Filters</div>", unsafe_allow_html=True)
        
        brand = st.selectbox("Brand", ["All"] + sorted(df['Brand'].dropna().unique().tolist()))
        veh_type = st.selectbox("Vehicle Type", ["All"] + sorted(df['Vehicle Type'].dropna().unique().tolist()))
        status = st.selectbox("Launch Status", ["All"] + sorted(df['Launch Status'].dropna().unique().tolist()))
        
        max_price = df['Price'].max() if pd.notnull(df['Price'].max()) else 10000000
        min_price = df['Price'].min() if pd.notnull(df['Price'].min()) else 0
        price_range = st.slider("Max Price (₹)", min_value=int(min_price), max_value=int(max_price), value=int(max_price), step=50000)
        
        st.markdown("<br>", unsafe_allow_html=True)
        # Use HTML for the reset button to inject SVG icon properly, but Streamlit button can't have raw HTML, so we use st.button and remove emoji
        if st.button("Reset Filters", type="secondary", use_container_width=True):
            st.rerun()

    # Filter Logic
    filtered_df = df.copy()
    filtered_b = b_df.copy()
    if brand != "All":
        filtered_df = filtered_df[filtered_df['Brand'] == brand]
        filtered_b = filtered_b[filtered_b['Brand'] == brand]
    if veh_type != "All":
        filtered_df = filtered_df[filtered_df['Vehicle Type'] == veh_type]
        filtered_b = filtered_b[filtered_b['Vehicle Type'] == veh_type]
    if status != "All":
        filtered_df = filtered_df[filtered_df['Launch Status'] == status]
        filtered_b = filtered_b[filtered_b['Launch Status'] == status]
    
    filtered_df = filtered_df[filtered_df['Price'] <= price_range]
    filtered_b = filtered_b[filtered_b['Price'] <= price_range]
    
    with st.sidebar:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f"<div style='text-align: center; color: var(--ev-primary); font-weight: 600;'>{len(filtered_df)} Vehicles Match Filters</div>", unsafe_allow_html=True)

    # Main Content Router
    if selected_page == "Overview":
        render_overview(filtered_df, df)
    elif selected_page == "EV Analytics":
        render_analytics_dashboard(filtered_df)
    elif selected_page == "Business Analysis":
        render_business_dashboard(filtered_df, filtered_b)
    elif selected_page == "EV Explorer":
        render_ev_explorer(filtered_df)

if __name__ == "__main__":
    main()
