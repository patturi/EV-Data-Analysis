import streamlit as st
from streamlit_app.components import kpi_card
from streamlit_app.formatters import format_currency, format_metric
from streamlit_app.icons import get_icon

def render_overview(df, full_df):
    sparkles_icon = get_icon("sparkles", size=16, color="var(--ev-primary)")
    
    # PREMIUM HERO SECTION
    st.markdown(f"""
<div style="background-image: linear-gradient(to right, rgba(11, 18, 32, 1) 0%, rgba(11, 18, 32, 0.85) 50%, rgba(11, 18, 32, 0.4) 100%), url('https://images.unsplash.com/photo-1617788138017-80ad40651399?auto=format&fit=crop&q=80&w=2000'); background-size: cover; background-position: center; border-radius: var(--ev-radius-2xl); padding: var(--ev-space-10) var(--ev-space-8); margin-bottom: var(--ev-space-10); margin-top: var(--ev-space-2); border: 1px solid var(--ev-border-subtle); box-shadow: var(--ev-shadow-lg); overflow: hidden;">
    <div style="max-width: 650px;">
        <div style="color: var(--ev-primary); font-weight: 700; letter-spacing: 0.15em; text-transform: uppercase; margin-bottom: var(--ev-space-4); font-size: 0.85rem; display: inline-flex; align-items: center; gap: var(--ev-space-2); background: rgba(16,185,129,0.1); padding: 4px 12px; border-radius: 20px; border: 1px solid rgba(16,185,129,0.2);">
            <div style="margin-top: 1px;">{sparkles_icon}</div>
            Market Intelligence
        </div>
        <h1 style="font-size: 3.5rem !important; line-height: 1.1; margin-bottom: var(--ev-space-6) !important; color: #FFFFFF !important; font-weight: 800 !important; letter-spacing: -0.03em; text-shadow: 0 4px 12px rgba(0,0,0,0.5);">Powering the<br>Electric Future</h1>
        <p style="font-size: 1.15rem; color: var(--ev-text-secondary); line-height: 1.6; margin-bottom: 0;">A professional intelligence platform providing deep analytical insights into pricing, battery performance, range metrics, and business value across the electric vehicle market.</p>
    </div>
</div>
""", unsafe_allow_html=True)

    if df.empty:
        st.warning("No data available for the selected filters.")
        return

    # KPI SECTION
    st.markdown("<h3 style='margin-bottom: var(--ev-space-4) !important;'>Market Snapshot</h3>", unsafe_allow_html=True)
    
    # Use standard Streamlit columns for the grid (Streamlit handles responsiveness decently here)
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        pct = (len(df)/len(full_df))*100 if len(full_df) > 0 else 0
        kpi_card("Total Vehicles", f"{len(df)}", f"{pct:.1f}% of market", "car", "up")
    with c2:
        kpi_card("Total Brands", f"{df['Brand'].nunique()}", "Active in dataset", "award", "activity")
    with c3:
        avail_count = len(df[df['Launch Status'] == 'Available'])
        apct = (avail_count/len(df))*100 if len(df) > 0 else 0
        kpi_card("Available Now", f"{avail_count}", f"{apct:.1f}% available", "shield-check", "up")
    with c4:
        kpi_card("Avg Price", format_currency(df['Price'].mean()), "Across all types", "dollar-sign", "activity")

    st.markdown("<div style='margin-top: var(--ev-space-4);'></div>", unsafe_allow_html=True)

    c5, c6, c7, c8 = st.columns(4)
    with c5:
        kpi_card("Avg Battery", format_metric(df['Battery Capacity kWh'].mean(), "kWh", 1), "Capacity", "battery", "activity")
    with c6:
        kpi_card("Avg City Range", format_metric(df['Range City km'].mean(), "km"), "City Commute", "map-pin", "up")
    with c7:
        kpi_card("Avg Top Speed", format_metric(df['Top Speed kmph'].mean(), "km/h"), "Performance", "zap", "activity")
    with c8:
        kpi_card("Avg Motor Power", format_metric(df['Motor Power Kw'].mean(), "kW", 1), "Power", "gauge", "activity")

    st.markdown("<div style='margin-top: var(--ev-space-8);'></div>", unsafe_allow_html=True)
