import streamlit as st
import pandas as pd
from streamlit_app.components import kpi_card, chart_container, chart_footer
from streamlit_app.formatters import format_currency, format_metric
from streamlit_app.icons import get_icon

def render_ev_explorer(df):
    st.markdown("<h1>EV Explorer</h1>", unsafe_allow_html=True)
    st.markdown('<p style="font-size: 1.1rem; color: var(--ev-text-secondary); margin-bottom: var(--ev-space-6);">Explore and compare detailed specifications of every vehicle in the dataset.</p>', unsafe_allow_html=True)
    
    if df.empty:
        st.warning("No data available for the selected filters.")
        return

    # Modern Search Bar
    search_query = st.text_input("🔍 Search Models", placeholder="Search by model name or brand...", label_visibility="collapsed")
    
    # Filter Data
    if search_query:
        display_df = df[df['Model'].str.contains(search_query, case=False, na=False) | df['Brand'].str.contains(search_query, case=False, na=False)]
    else:
        display_df = df

    if display_df.empty:
        st.info("No vehicles match your search query.")
        return

    st.markdown("<div style='margin-top: var(--ev-space-6);'></div>", unsafe_allow_html=True)
    
    c1, c2 = st.columns([1, 2])
    
    with c1:
        st.markdown("<h3 style='font-size: 1.1rem; margin-bottom: var(--ev-space-4);'>Select Vehicle</h3>", unsafe_allow_html=True)
        selected_model = st.selectbox("Vehicle", display_df['Model'].tolist(), label_visibility="collapsed")
        vehicle_data = display_df[display_df['Model'] == selected_model].iloc[0]
        
        # Styled Vehicle Summary Card
        brand_icon = get_icon("car", size=24, color="var(--ev-text-muted)")
        st.markdown(f"""
        <div style="background-color: var(--ev-surface-elevated); border: 1px solid var(--ev-border-subtle); border-radius: var(--ev-radius-lg); padding: var(--ev-space-6); text-align: center; margin-top: var(--ev-space-4); box-shadow: var(--ev-shadow-md);">
            <div style="background-color: var(--ev-bg); width: 64px; height: 64px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin: 0 auto var(--ev-space-4) auto; border: 1px solid var(--ev-border);">
                {brand_icon}
            </div>
            <div style="font-size: 0.9rem; color: var(--ev-text-muted); text-transform: uppercase; letter-spacing: 0.05em; font-weight: 600;">{vehicle_data['Brand']}</div>
            <div style="font-size: 1.5rem; font-weight: 800; color: var(--ev-text); margin: var(--ev-space-2) 0;">{vehicle_data['Model']}</div>
            <div style="display: inline-block; background-color: rgba(16, 185, 129, 0.1); color: var(--ev-primary); padding: 4px 12px; border-radius: 20px; font-size: 0.75rem; font-weight: 700; text-transform: uppercase; border: 1px solid rgba(16, 185, 129, 0.2);">
                {vehicle_data['Vehicle Type']}
            </div>
            <div style="margin-top: var(--ev-space-4); font-size: 1.75rem; font-weight: 700; color: var(--ev-primary);">
                {format_currency(vehicle_data['Price'])}
            </div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("<h3 style='font-size: 1.1rem; margin-bottom: var(--ev-space-4);'>Technical Specifications</h3>", unsafe_allow_html=True)
        
        # Spec Grid using Streamlit Columns (acting as CSS grid)
        s1, s2, s3 = st.columns(3)
        with s1:
            kpi_card("Battery", format_metric(vehicle_data['Battery Capacity kWh'], "kWh", 1), icon_name="battery", trend="activity")
        with s2:
            kpi_card("City Range", format_metric(vehicle_data['Range City km'], "km"), icon_name="map-pin", trend="activity")
        with s3:
            kpi_card("Top Speed", format_metric(vehicle_data['Top Speed kmph'], "km/h"), icon_name="gauge", trend="activity")
            
        st.markdown("<div style='margin-top: var(--ev-space-4);'></div>", unsafe_allow_html=True)
        
        s4, s5, s6 = st.columns(3)
        with s4:
            kpi_card("Motor Power", format_metric(vehicle_data['Motor Power Kw'], "kW", 1), icon_name="zap", trend="activity")
        with s5:
            kpi_card("Torque", format_metric(vehicle_data['Torque Nm'], "Nm", 0), icon_name="activity", trend="activity")
        with s6:
            kpi_card("AC Charging", f"{vehicle_data.get('Charging Time 0 100 Hr', 'N/A')}h", icon_name="battery-charging", trend="activity")
            
        st.markdown("<div style='margin-top: var(--ev-space-4);'></div>", unsafe_allow_html=True)
        
        # Detailed Details Table
        st.markdown(f"""
        <div style="background-color: var(--ev-surface); border: 1px solid var(--ev-border-subtle); border-radius: var(--ev-radius-lg); overflow: hidden; box-shadow: var(--ev-shadow-sm);">
            <div style="padding: var(--ev-space-3) var(--ev-space-4); border-bottom: 1px solid var(--ev-border-subtle); background-color: var(--ev-surface-elevated); font-size: 0.85rem; font-weight: 700; color: var(--ev-text-muted); text-transform: uppercase;">Additional Information</div>
            <div style="padding: var(--ev-space-4);">
                <div style="display: flex; justify-content: space-between; padding: var(--ev-space-2) 0; border-bottom: 1px dashed var(--ev-border-subtle);">
                    <span style="color: var(--ev-text-secondary); font-size: 0.9rem;">Launch Status</span>
                    <span style="color: var(--ev-text); font-weight: 600; font-size: 0.9rem;">{vehicle_data['Launch Status']}</span>
                </div>
                <div style="display: flex; justify-content: space-between; padding: var(--ev-space-2) 0; border-bottom: 1px dashed var(--ev-border-subtle);">
                    <span style="color: var(--ev-text-secondary); font-size: 0.9rem;">Charging Type</span>
                    <span style="color: var(--ev-text); font-weight: 600; font-size: 0.9rem;">{vehicle_data.get('Charging Type', 'N/A')}</span>
                </div>
                <div style="display: flex; justify-content: space-between; padding: var(--ev-space-2) 0; border-bottom: 1px dashed var(--ev-border-subtle);">
                    <span style="color: var(--ev-text-secondary); font-size: 0.9rem;">Highway Range</span>
                    <span style="color: var(--ev-text); font-weight: 600; font-size: 0.9rem;">{format_metric(vehicle_data.get('Range Highway km', None), 'km')}</span>
                </div>
                <div style="display: flex; justify-content: space-between; padding: var(--ev-space-2) 0;">
                    <span style="color: var(--ev-text-secondary); font-size: 0.9rem;">Fast Charging Time</span>
                    <span style="color: var(--ev-text); font-weight: 600; font-size: 0.9rem;">{vehicle_data.get('Fast Charging Time', 'N/A')}</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='margin-top: var(--ev-space-8);'></div>", unsafe_allow_html=True)
    
    # Complete Data Table
    chart_container("Complete Vehicle Database", "Filterable dataset", "search")
    
    # Select columns to display for clarity
    display_cols = ['Brand', 'Model', 'Vehicle Type', 'Price', 'Battery Capacity kWh', 'Range City km', 'Launch Status']
    # Filter for columns that actually exist
    existing_cols = [c for c in display_cols if c in display_df.columns]
    
    st.dataframe(
        display_df[existing_cols].style.format({'Price': '₹{:,.0f}'}), 
        use_container_width=True, 
        height=400,
        hide_index=True
    )
    chart_footer("Dataset can be exported directly via the table controls.")
