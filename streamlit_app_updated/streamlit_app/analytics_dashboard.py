import streamlit as st
import plotly.express as px
from streamlit_app_updated.streamlit_app.components import kpi_card, page_header, section_header, insight_card, chart_container, chart_footer, apply_ev_plotly_theme
from streamlit_app_updated.streamlit_app.formatters import format_currency, format_metric

COLOR_MAP = {
    "Available": "#10B981", "Upcoming": "#3B82F6", "Concept": "#F59E0B",
    "Car": "#10B981", "Scooter": "#3B82F6", "Bike": "#8B5CF6"
}


def _plot(fig, height=330):
    fig = apply_ev_plotly_theme(fig)
    fig.update_layout(height=height)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False, "responsive": True})


def render_analytics_dashboard(df):
    page_header(
        "EV Analytics",
        "Explore market structure, pricing, battery efficiency, performance and charging behavior across the cleaned EV dataset.",
        "DEEP-DIVE ANALYTICS",
        "chart",
    )
    if df.empty:
        st.warning("No data available for the selected filters.")
        return

    tab1, tab2, tab3, tab4, tab5 = st.tabs(["Market Overview", "Price Analysis", "Battery & Range", "Performance", "Charging"])

    with tab1:
        section_header("Market Composition", "How the current vehicle mix and launch pipeline are distributed.", "MARKET")
        c1, c2, c3 = st.columns([1, 1, 1.35])
        with c1:
            chart_container("Vehicle Segments", "Distribution by vehicle type", "car-front")
            d = df["Vehicle Type"].value_counts().reset_index()
            _plot(px.pie(d, values="count", names="Vehicle Type", hole=.68, color="Vehicle Type", color_discrete_map=COLOR_MAP), 300)
            chart_footer(f"{d.iloc[0]['Vehicle Type']} is the most represented vehicle type in the filtered dataset.")
        with c2:
            chart_container("Launch Status", "Current market availability", "calendar-clock")
            d = df["Launch Status"].value_counts().reset_index()
            _plot(px.pie(d, values="count", names="Launch Status", hole=.68, color="Launch Status", color_discrete_map=COLOR_MAP), 300)
            available = (df["Launch Status"].eq("Available").mean() * 100)
            chart_footer(f"{available:.1f}% of filtered vehicles are currently marked Available.")
        with c3:
            chart_container("Leading Brands", "Manufacturers with the most listed vehicles", "building-2")
            d = df["Brand"].value_counts().head(8).reset_index()
            fig = px.bar(d, x="count", y="Brand", orientation="h", color_discrete_sequence=["#3B82F6"])
            fig.update_layout(yaxis={"categoryorder": "total ascending"}, xaxis_title="Vehicles", yaxis_title="")
            _plot(fig, 300)
            chart_footer(f"{d.iloc[0]['Brand']} leads the current filtered market by vehicle count.")

    with tab2:
        section_header("Price Landscape", "Compare the center, spread and relationship between price and driving range.", "PRICE")
        p1, p2, p3, p4 = st.columns(4)
        metrics = [("Minimum", df["Price"].min()), ("Median", df["Price"].median()), ("Average", df["Price"].mean()), ("Maximum", df["Price"].max())]
        for col, (label, value) in zip((p1,p2,p3,p4), metrics):
            with col: kpi_card(label, format_currency(value), "Vehicle price", "indian-rupee", "neutral")
        insight_card("Price Distribution", format_currency(df["Price"].mean()), "The average price is above the median, showing that premium vehicles pull the mean upward.", "chart-no-axes-combined", "var(--ev-amber)")
        c1, c2 = st.columns(2)
        with c1:
            chart_container("Price Distribution", "Price concentration across vehicle types", "bar-chart")
            fig = px.histogram(df, x="Price", nbins=28, color="Vehicle Type", color_discrete_map=COLOR_MAP)
            fig.update_layout(xaxis_title="Price (₹)", yaxis_title="Vehicles")
            _plot(fig, 340); chart_footer("The long right tail is driven by premium EVs.")
        with c2:
            chart_container("Price vs City Range", "Relationship between purchase price and range", "route")
            fig = px.scatter(df, x="Price", y="Range City km", color="Vehicle Type", color_discrete_map=COLOR_MAP, hover_name="Model", log_x=True)
            fig.update_layout(xaxis_title="Price (₹, log scale)", yaxis_title="City Range (km)")
            fig.update_traces(marker=dict(size=9, line=dict(width=1, color="#07111F")), opacity=.85)
            _plot(fig, 340); chart_footer("A logarithmic price axis makes budget and premium segments easier to compare.")

    with tab3:
        section_header("Battery & Range", "Understand the relationship between energy storage and usable driving range.", "BATTERY")
        b1,b2,b3,b4 = st.columns(4)
        for col, label, value, unit, icon in [
            (b1,"Average Battery",df["Battery Capacity kWh"].mean(),"kWh","battery-charging"),
            (b2,"Maximum Battery",df["Battery Capacity kWh"].max(),"kWh","battery-charging"),
            (b3,"Average City Range",df["Range City km"].mean(),"km","map-pin"),
            (b4,"Maximum City Range",df["Range City km"].max(),"km","route"),
        ]:
            with col: kpi_card(label, format_metric(value, unit, 1 if unit=="kWh" else 0), "Current filtered dataset", icon, "neutral")
        insight_card("Battery ↔ City Range", "r = 0.951", "The completed analysis found a very strong positive correlation between battery capacity and city range.", "trending-up", "var(--ev-primary)")
        c1,c2 = st.columns(2)
        with c1:
            chart_container("Battery Capacity vs City Range", "Higher-capacity packs generally support longer range", "battery-charging")
            fig=px.scatter(df,x="Battery Capacity kWh",y="Range City km",color="Vehicle Type",color_discrete_map=COLOR_MAP,hover_name="Model")
            fig.update_layout(xaxis_title="Battery (kWh)", yaxis_title="City Range (km)")
            _plot(fig,350); chart_footer("Use the hover values to compare battery size and range at vehicle level.")
        with c2:
            chart_container("Range Efficiency Leaders", "Highest city range per kWh", "zap")
            eff=df.dropna(subset=["Range per kWh"]).sort_values("Range per kWh",ascending=False).head(8)
            fig=px.bar(eff,x="Range per kWh",y="Model",orientation="h",color="Vehicle Type",color_discrete_map=COLOR_MAP)
            fig.update_layout(yaxis={"categoryorder":"total ascending"},xaxis_title="km/kWh",yaxis_title="")
            _plot(fig,350); chart_footer("Range-per-kWh is most useful when comparing energy efficiency rather than absolute range.")

    with tab4:
        section_header("Performance", "Compare speed, motor power and performance value across the market.", "PERFORMANCE")
        p1,p2,p3=st.columns(3)
        for col,label,value,unit,icon in [
            (p1,"Highest Top Speed",df["Top Speed kmph"].max(),"km/h","gauge"),
            (p2,"Highest Motor Power",df["Motor Power Kw"].max(),"kW","zap"),
            (p3,"Highest Torque",df["Torque Nm"].max(),"Nm","activity"),
        ]:
            with col: kpi_card(label,format_metric(value,unit,1),"Dataset maximum",icon,"up")
        c1,c2=st.columns(2)
        with c1:
            chart_container("Motor Power vs Top Speed", "Performance relationship", "gauge")
            d=df.dropna(subset=["Motor Power Kw","Top Speed kmph"])
            fig=px.scatter(d,x="Motor Power Kw",y="Top Speed kmph",color="Vehicle Type",color_discrete_map=COLOR_MAP,hover_name="Model")
            fig.update_layout(xaxis_title="Motor Power (kW)",yaxis_title="Top Speed (km/h)")
            _plot(fig,350); chart_footer("The scatter view separates high-power performance vehicles from mainstream EVs.")
        with c2:
            chart_container("Performance-to-Price Leaders", "Top combined speed × power per lakh", "trophy")
            d=df.dropna(subset=["Performance per Lakh"]).sort_values("Performance per Lakh",ascending=False).head(8)
            fig=px.bar(d,x="Performance per Lakh",y="Model",orientation="h",color="Vehicle Type",color_discrete_map=COLOR_MAP)
            fig.update_layout(yaxis={"categoryorder":"total ascending"},xaxis_title="Performance per Lakh",yaxis_title="")
            _plot(fig,350); chart_footer("This metric highlights performance delivered relative to vehicle price.")

    with tab5:
        section_header("Charging", "Explore charging technology, charging time and its relationship with range.", "CHARGING")
        c1,c2=st.columns(2)
        with c1:
            chart_container("Charging Time vs City Range", "Full-charge time compared with range", "battery-charging")
            d=df.dropna(subset=["Charging Time 0 100 Hr","Range City km"])
            fig=px.scatter(d,x="Charging Time 0 100 Hr",y="Range City km",color="Vehicle Type",color_discrete_map=COLOR_MAP,hover_name="Model")
            fig.update_layout(xaxis_title="0–100% Charging Time (hours)",yaxis_title="City Range (km)")
            _plot(fig,350); chart_footer("Charging time should be interpreted alongside battery size, range and charging type.")
        with c2:
            chart_container("Fastest 0–100% Charging", "Vehicles with the shortest full-charge time", "calendar-clock")
            d=df.dropna(subset=["Charging Time 0 100 Hr"]).sort_values("Charging Time 0 100 Hr").head(8)
            fig=px.bar(d,x="Charging Time 0 100 Hr",y="Model",orientation="h",color="Vehicle Type",color_discrete_map=COLOR_MAP)
            fig.update_layout(yaxis={"categoryorder":"total descending"},xaxis_title="Hours",yaxis_title="")
            _plot(fig,350); chart_footer("Lower values indicate shorter reported 0–100% charging time.")
