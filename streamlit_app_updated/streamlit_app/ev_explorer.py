import html
import streamlit as st
from streamlit_app_updated.streamlit_app.components import kpi_card, page_header, section_header, chart_container, chart_footer, badge
from streamlit_app_updated.streamlit_app.formatters import format_currency, format_metric
from streamlit_app_updated.streamlit_app.icons import get_icon


def _fmt(value, unit="", decimals=0):
    return format_metric(value, unit, decimals) if value is not None else "N/A"


def render_ev_explorer(df):
    page_header(
        "Find the Right EV",
        "Search the dataset, inspect specifications and compare the vehicles that match your requirements.",
        "INTERACTIVE VEHICLE EXPLORER",
        "search",
    )

    if df.empty:
        st.warning("No data available for the selected filters.")
        return

    q = st.text_input("Search", placeholder="Search by brand or model…", label_visibility="collapsed", key="ev_explorer_search")
    display_df = df.copy()
    if q:
        mask = display_df["Model"].astype(str).str.contains(q, case=False, na=False) | display_df["Brand"].astype(str).str.contains(q, case=False, na=False)
        display_df = display_df[mask]

    if display_df.empty:
        st.info("No vehicles match your search.")
        return

    section_header("Vehicle Match", f"{len(display_df):,} vehicle(s) match the current search and dashboard filters.", "EXPLORER")
    models = display_df["Model"].astype(str).tolist()
    selected_model = st.selectbox("Select vehicle", models, label_visibility="collapsed", key="ev_selected_model")
    vehicle = display_df[display_df["Model"].astype(str) == selected_model].iloc[0]

    left, right = st.columns([0.9, 1.7], gap="large")
    with left:
        status = str(vehicle.get("Launch Status", "N/A"))
        tone = "green" if status.lower() == "available" else "blue" if status.lower() == "upcoming" else "orange"
        st.markdown(
            f'''<div class="ev-kpi-card" style="height:100%; border-color:var(--ev-border);">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:8px">{badge(str(vehicle.get('Vehicle Type','EV')), 'blue')}{badge(status, tone)}</div>
                <div style="margin-top:22px;color:var(--ev-text-muted);font-size:11px;font-weight:800;letter-spacing:.1em;text-transform:uppercase">{html.escape(str(vehicle.get('Brand','')))}</div>
                <div class="ev-vehicle-title" style="margin-top:8px; color:var(--ev-text); font-size:24px; font-weight:800;">{html.escape(str(vehicle.get('Model','')))}</div>
                <div class="ev-vehicle-price" style="margin-top:10px; color:var(--ev-lime); font-size:22px; font-weight:700;">{format_currency(vehicle.get('Price'))}</div>
                <div style="margin-top:18px;color:var(--ev-text-muted);font-size:11px;line-height:1.6">Selected from the cleaned EV master dataset. Use the specification panel to compare the vehicle's core operating profile.</div>
            </div>''',
            unsafe_allow_html=True,
        )

    with right:
        section_header("Core Specifications", "A compact operating profile for the selected vehicle.", "SELECTED VEHICLE")
        specs = [
            ("Battery", _fmt(vehicle.get("Battery Capacity kWh"), "kWh", 1), "battery"),
            ("City Range", _fmt(vehicle.get("Range City km"), "km"), "map-pin"),
            ("Top Speed", _fmt(vehicle.get("Top Speed kmph"), "km/h"), "gauge"),
            ("Motor Power", _fmt(vehicle.get("Motor Power Kw"), "kW", 1), "zap"),
            ("Torque", _fmt(vehicle.get("Torque Nm"), "Nm"), "activity"),
            ("0–100 Charging", _fmt(vehicle.get("Charging Time 0 100 Hr"), "hr", 1), "battery-charging"),
        ]
        cols = st.columns(3)
        for col, (label, value, icon) in zip(cols * 2, specs):
            with col:
                kpi_card(label, value, "Selected vehicle", icon, "neutral")

    section_header("Additional Information", "Specifications that influence real-world use and ownership decisions.", "DETAILS")
    d1, d2, d3, d4 = st.columns(4)
    details = [
        ("Highway Range", _fmt(vehicle.get("Range Highway km"), "km"), "route"),
        ("Charging Type", str(vehicle.get("Charging Type", "N/A")), "battery-charging"),
        ("Motor Type", str(vehicle.get("Motor Type", "N/A")), "zap"),
        ("Drive Type", str(vehicle.get("Drive Type", "N/A")), "route"),
    ]
    for col, (label, value, icon) in zip((d1, d2, d3, d4), details):
        with col:
            st.markdown(f'''<div class="ev-spec"><div class="ev-kpi-top"><span class="ev-spec-label">{html.escape(label)}</span>{get_icon(icon,15,'var(--ev-primary)',2)}</div><div class="ev-spec-value" style="font-size:15px">{html.escape(str(value))}</div></div>''', unsafe_allow_html=True)

    section_header("Vehicle Database", "The filtered rows available for further inspection or export.", "DATA")
    cols = ["Brand", "Model", "Vehicle Type", "Price", "Battery Capacity kWh", "Range City km", "Top Speed kmph", "Launch Status"]
    cols = [c for c in cols if c in display_df.columns]
    table = display_df[cols].copy()
    if "Price" in table.columns:
        table["Price"] = table["Price"].map(lambda x: format_currency(x))
    st.dataframe(table, use_container_width=True, hide_index=True, height=420)
