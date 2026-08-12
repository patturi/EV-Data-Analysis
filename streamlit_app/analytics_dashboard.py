import streamlit as st
import plotly.express as px
import pandas as pd
from streamlit_app.components import kpi_card, insight_card, chart_container, chart_footer, apply_ev_plotly_theme
from streamlit_app.formatters import format_currency, format_metric

# Semantic Color Mapping using Design Tokens
COLOR_MAP = {
    "Available": "#10B981", # Primary Green
    "Upcoming": "#3B82F6",  # Blue
    "Concept": "#F59E0B",   # Warning Orange
    "Car": "#10B981",
    "Scooter": "#3B82F6",
    "Bike": "#8B5CF6"       # Purple
}

def render_analytics_dashboard(df):
    st.markdown("<h1>EV Analytics</h1>", unsafe_allow_html=True)
    st.markdown('<p style="font-size: 1.1rem; color: var(--ev-text-secondary); margin-bottom: var(--ev-space-6);">Deep dive into EV market performance across pricing, range, battery, performance & charging.</p>', unsafe_allow_html=True)
    
    if df.empty:
        st.warning("No data available for the selected filters.")
        return

    # Tabs for Sub-Navigation
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Market Overview", 
        "Price Analysis", 
        "Battery & Range", 
        "Performance", 
        "Charging"
    ])

    # ------------------------------------------------------------
    # TAB 1: MARKET OVERVIEW
    # ------------------------------------------------------------
    with tab1:
        st.markdown("<div style='margin-top: var(--ev-space-6);'></div>", unsafe_allow_html=True)
        c_left, c_mid, c_right = st.columns([1, 1, 1.5])
        
        with c_left:
            chart_container("Vehicle Segments", "Distribution by form factor", "car")
            type_dist = df['Vehicle Type'].value_counts().reset_index()
            fig_type = px.pie(type_dist, values='count', names='Vehicle Type', hole=0.7, color='Vehicle Type', color_discrete_map=COLOR_MAP)
            fig_type = apply_ev_plotly_theme(fig_type)
            fig_type.update_traces(textposition='inside', textinfo='percent', marker=dict(line=dict(color='#1E293B', width=2)))
            fig_type.update_layout(showlegend=True, legend=dict(orientation="h", y=-0.1))
            st.plotly_chart(fig_type, use_container_width=True, config={'displayModeBar': False})
            top_type = type_dist.iloc[0]['Vehicle Type'] if not type_dist.empty else "N/A"
            chart_footer(f"{top_type}s dominate the dataset.")
            
        with c_mid:
            chart_container("Launch Status", "Market availability", "activity")
            status_dist = df['Launch Status'].value_counts().reset_index()
            fig_status = px.pie(status_dist, values='count', names='Launch Status', hole=0.7, color='Launch Status', color_discrete_map=COLOR_MAP)
            fig_status = apply_ev_plotly_theme(fig_status)
            fig_status.update_traces(textposition='inside', textinfo='percent', marker=dict(line=dict(color='#1E293B', width=2)))
            fig_status.update_layout(showlegend=True, legend=dict(orientation="h", y=-0.1))
            st.plotly_chart(fig_status, use_container_width=True, config={'displayModeBar': False})
            avail_pct = (len(df[df['Launch Status'] == 'Available']) / len(df)) * 100 if len(df) > 0 else 0
            chart_footer(f"{avail_pct:.1f}% are currently available.")
            
        with c_right:
            chart_container("Top Brands", "Leading manufacturers by volume", "award")
            brand_counts = df['Brand'].value_counts().head(7).reset_index()
            fig_brand = px.bar(brand_counts, x='count', y='Brand', orientation='h', color_discrete_sequence=['#3B82F6'])
            fig_brand = apply_ev_plotly_theme(fig_brand)
            fig_brand.update_layout(yaxis={'categoryorder':'total ascending'}, xaxis_title="Vehicles", yaxis_title="")
            fig_brand.update_traces(marker_line_width=0, opacity=0.9)
            st.plotly_chart(fig_brand, use_container_width=True, config={'displayModeBar': False})
            top_brand = brand_counts.iloc[0]['Brand'] if not brand_counts.empty else "N/A"
            chart_footer(f"{top_brand} leads the market with the most distinct EV models.")

    # ------------------------------------------------------------
    # TAB 2: PRICE ANALYSIS
    # ------------------------------------------------------------
    with tab2:
        st.markdown("<div style='margin-top: var(--ev-space-6);'></div>", unsafe_allow_html=True)
        p1, p2, p3, p4 = st.columns(4)
        with p1:
            kpi_card("Minimum Price", format_currency(df['Price'].min()), icon_name="dollar-sign")
        with p2:
            kpi_card("Median Price", format_currency(df['Price'].median()), icon_name="dollar-sign")
        with p3:
            kpi_card("Average Price", format_currency(df['Price'].mean()), icon_name="dollar-sign")
        with p4:
            kpi_card("Maximum Price", format_currency(df['Price'].max()), icon_name="dollar-sign")

        insight_card("Price Distribution is Right-Skewed", "Premium Bias", "The average price is substantially higher than the median price, indicating a right-skewed distribution driven by expensive premium segments.", "bar-chart", "var(--ev-warning)")

        c1, c2 = st.columns(2)
        with c1:
            chart_container("Price Distribution", "Histogram across vehicle segments", "bar-chart")
            fig_price_dist = px.histogram(df, x="Price", nbins=30, color="Vehicle Type", color_discrete_map=COLOR_MAP)
            fig_price_dist = apply_ev_plotly_theme(fig_price_dist)
            fig_price_dist.update_layout(xaxis_title="Price (₹)", yaxis_title="Count")
            fig_price_dist.update_traces(marker_line_width=0, opacity=0.9)
            st.plotly_chart(fig_price_dist, use_container_width=True, config={'displayModeBar': False})
            chart_footer("Most vehicles cluster in the lower to mid-tier price ranges.")
            
        with c2:
            chart_container("Price vs Range", "City range scaled by price (Log Scale)", "route")
            fig_price_range = px.scatter(df, x="Price", y="Range City km", color="Vehicle Type", color_discrete_map=COLOR_MAP, hover_name="Model", log_x=True)
            fig_price_range = apply_ev_plotly_theme(fig_price_range)
            fig_price_range.update_layout(xaxis_title="Price (₹)", yaxis_title="City Range (km)")
            fig_price_range.update_traces(marker=dict(size=8, line=dict(width=0)), opacity=0.8)
            st.plotly_chart(fig_price_range, use_container_width=True, config={'displayModeBar': False})
            chart_footer("Logarithmic scale reveals diminishing range returns at ultra-premium prices.")

    # ------------------------------------------------------------
    # TAB 3: BATTERY & RANGE
    # ------------------------------------------------------------
    with tab3:
        st.markdown("<div style='margin-top: var(--ev-space-6);'></div>", unsafe_allow_html=True)
        b1, b2, b3, b4 = st.columns(4)
        with b1:
            kpi_card("Avg Battery", format_metric(df['Battery Capacity kWh'].mean(), "kWh", 1), icon_name="battery")
        with b2:
            kpi_card("Max Battery", format_metric(df['Battery Capacity kWh'].max(), "kWh", 1), icon_name="battery", trend="up")
        with b3:
            kpi_card("Avg Range", format_metric(df['Range City km'].mean(), "km"), icon_name="map-pin")
        with b4:
            kpi_card("Max Range", format_metric(df['Range City km'].max(), "km"), icon_name="map-pin", trend="up")

        insight_card("Strong Correlation: Battery vs Range", "r = 0.951", "Battery Capacity vs City Range shows an extremely strong positive correlation, confirming battery size is the primary determinant of range.", "trending-up", "var(--ev-primary)")

        c1, c2 = st.columns(2)
        with c1:
            chart_container("Battery vs Range", "Linear relationship across models", "battery")
            fig_batt_range = px.scatter(df, x="Battery Capacity kWh", y="Range City km", color="Vehicle Type", color_discrete_map=COLOR_MAP, hover_name="Model")
            fig_batt_range = apply_ev_plotly_theme(fig_batt_range)
            fig_batt_range.update_layout(xaxis_title="Battery (kWh)", yaxis_title="City Range (km)")
            fig_batt_range.update_traces(marker=dict(size=8, line=dict(width=0)), opacity=0.8)
            st.plotly_chart(fig_batt_range, use_container_width=True, config={'displayModeBar': False})
            chart_footer("The relationship holds strictly linear across all vehicle segments.")

        with c2:
            chart_container("Efficiency Leaders", "Highest km per kWh", "zap")
            eff = df.dropna(subset=['Range per kWh']).sort_values('Range per kWh', ascending=False).head(8)
            fig_eff = px.bar(eff, x='Range per kWh', y='Model', orientation='h', color='Vehicle Type', color_discrete_map=COLOR_MAP)
            fig_eff = apply_ev_plotly_theme(fig_eff)
            fig_eff.update_layout(yaxis={'categoryorder':'total ascending'}, xaxis_title="Efficiency (km/kWh)", yaxis_title="")
            fig_eff.update_traces(marker_line_width=0)
            st.plotly_chart(fig_eff, use_container_width=True, config={'displayModeBar': False})
            chart_footer("Lighter vehicles (scooters/bikes) dominate absolute efficiency.")

    # ------------------------------------------------------------
    # TAB 4: PERFORMANCE
    # ------------------------------------------------------------
    with tab4:
        st.markdown("<div style='margin-top: var(--ev-space-6);'></div>", unsafe_allow_html=True)
        pf1, pf2, pf3 = st.columns(3)
        with pf1:
            kpi_card("Top Speed Record", format_metric(df['Top Speed kmph'].max(), "km/h"), icon_name="gauge", trend="up")
        with pf2:
            kpi_card("Max Motor Power", format_metric(df['Motor Power Kw'].max(), "kW"), icon_name="zap", trend="up")
        with pf3:
            kpi_card("Peak Torque", format_metric(df['Torque Nm'].max(), "Nm"), icon_name="activity", trend="up")

        c1, c2 = st.columns(2)
        with c1:
            chart_container("Speed vs Power", "Diminishing returns in top speed", "gauge")
            fig_perf_scatter = px.scatter(df, x="Motor Power Kw", y="Top Speed kmph", color="Vehicle Type", color_discrete_map=COLOR_MAP, hover_name="Model")
            fig_perf_scatter = apply_ev_plotly_theme(fig_perf_scatter)
            fig_perf_scatter.update_layout(xaxis_title="Motor Power (kW)", yaxis_title="Top Speed (km/h)")
            fig_perf_scatter.update_traces(marker=dict(size=8, line=dict(width=0)), opacity=0.8)
            st.plotly_chart(fig_perf_scatter, use_container_width=True, config={'displayModeBar': False})
            chart_footer("Higher motor power yields logarithmic increases in top speed.")

        with c2:
            chart_container("Performance Value", "Best Performance-to-Price Ratio", "trophy")
            perf_price = df.dropna(subset=['Performance per Lakh']).sort_values('Performance per Lakh', ascending=False).head(8)
            fig_pp = px.bar(perf_price, x='Performance per Lakh', y='Model', orientation='h', color='Vehicle Type', color_discrete_map=COLOR_MAP)
            fig_pp = apply_ev_plotly_theme(fig_pp)
            fig_pp.update_layout(yaxis={'categoryorder':'total ascending'}, xaxis_title="Performance Score per Lakh", yaxis_title="")
            fig_pp.update_traces(marker_line_width=0)
            st.plotly_chart(fig_pp, use_container_width=True, config={'displayModeBar': False})
            chart_footer("Mid-tier EVs often provide the best raw performance per rupee.")

    # ------------------------------------------------------------
    # TAB 5: CHARGING
    # ------------------------------------------------------------
    with tab5:
        st.markdown("<div style='margin-top: var(--ev-space-6);'></div>", unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            chart_container("Charging vs Range", "Hours required for full charge", "battery-charging")
            fig_charge_scatter = px.scatter(df, x="Charging Time 0 100 Hr", y="Range City km", color="Vehicle Type", color_discrete_map=COLOR_MAP, hover_name="Model")
            fig_charge_scatter = apply_ev_plotly_theme(fig_charge_scatter)
            fig_charge_scatter.update_layout(xaxis_title="Charging Time (Hrs)", yaxis_title="City Range (km)")
            fig_charge_scatter.update_traces(marker=dict(size=8, line=dict(width=0)), opacity=0.8)
            st.plotly_chart(fig_charge_scatter, use_container_width=True, config={'displayModeBar': False})
            chart_footer("Vehicles with massive ranges naturally require longer AC charging times.")

        with c2:
            chart_container("Fastest AC Charging", "Quickest 0-100% Times", "clock")
            fastest_charge = df.dropna(subset=['Charging Time 0 100 Hr']).sort_values('Charging Time 0 100 Hr').head(8)
            fig_fast_charge = px.bar(fastest_charge, x='Charging Time 0 100 Hr', y='Model', orientation='h', color='Vehicle Type', color_discrete_map=COLOR_MAP)
            fig_fast_charge = apply_ev_plotly_theme(fig_fast_charge)
            fig_fast_charge.update_layout(yaxis={'categoryorder':'total descending'}, xaxis_title="Hours (0-100%)", yaxis_title="")
            fig_fast_charge.update_traces(marker_line_width=0)
            st.plotly_chart(fig_fast_charge, use_container_width=True, config={'displayModeBar': False})
            chart_footer("Smaller batteries (scooters) dominate the fastest AC charging times.")
