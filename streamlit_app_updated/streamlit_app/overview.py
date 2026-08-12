import html
import streamlit as st
from streamlit_app_updated.streamlit_app.components import kpi_card, page_header, section_header, badge
from streamlit_app_updated.streamlit_app.formatters import format_currency, format_metric
from streamlit_app_updated.streamlit_app.icons import get_icon


def _v(row, col, default="N/A"):
    try:
        value = row.get(col, default)
        return default if value is None else value
    except Exception:
        return default


def render_overview(df, full_df):
    if df.empty:
        page_header("EV Market Intelligence", "Explore the electric vehicle market across price, range, battery, performance and charging.")
        st.warning("No data available for the selected filters.")
        return

    page_header(
        "Powering the Electric Future",
        "A decision-ready view of the EV market, combining vehicle specifications, market structure and business value.",
        "EV MARKET INTELLIGENCE",
        "sparkles",
    )

    top_range = df.loc[df["Range City km"].idxmax()] if "Range City km" in df.columns and not df["Range City km"].dropna().empty else None
    top_speed = df.loc[df["Top Speed kmph"].idxmax()] if "Top Speed kmph" in df.columns and not df["Top Speed kmph"].dropna().empty else None
    image_url = "https://images.unsplash.com/photo-1617788138017-80ad40651399?auto=format&fit=crop&q=85&w=1600"

    range_value = f"{_v(top_range, 'Range City km', 0):,.0f} km" if top_range is not None else "—"
    battery_value = f"{_v(top_range, 'Battery Capacity kWh', 0):,.1f} kWh" if top_range is not None else "—"
    speed_value = f"{_v(top_speed, 'Top Speed kmph', 0):,.0f} km/h" if top_speed is not None else "—"

    st.markdown(
        f'''<section class="ev-hero">
            <div class="ev-hero-copy">
                <div class="ev-eyebrow">{get_icon('zap', 13, 'var(--ev-lime)', 2)} <span>DATA-DRIVEN EV INTELLIGENCE</span></div>
                <div class="ev-hero-title">Powering the<br>Electric Future.</div>
                <div class="ev-hero-description">Understand where the EV market stands today — from affordability and battery efficiency to performance, charging and the vehicles that deliver the strongest overall value.</div>
                <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:22px">
                    {badge(f'{len(df)} vehicles', 'green')}
                    {badge(f'{df["Brand"].nunique()} brands', 'blue')}
                    {badge('118-row analytical dataset', 'orange') if len(full_df) == 118 else ''}
                </div>
            </div>
            <div class="ev-hero-media">
                <img src="{image_url}" alt="Modern electric vehicle" />
                <div class="ev-hero-stat">
                    <div class="ev-floating-stat"><strong>{range_value}</strong><span>Top city range</span></div>
                    <div class="ev-floating-stat"><strong>{battery_value}</strong><span>Battery</span></div>
                    <div class="ev-floating-stat"><strong>{speed_value}</strong><span>Top speed</span></div>
                </div>
            </div>
        </section>''',
        unsafe_allow_html=True,
    )

    section_header("Market Snapshot", "The fastest way to understand the size, availability and economics of the current dataset.", "EXECUTIVE OVERVIEW")
    c1, c2, c3, c4 = st.columns(4)
    pct = (len(df) / len(full_df) * 100) if len(full_df) else 0
    avail_count = int((df["Launch Status"] == "Available").sum()) if "Launch Status" in df.columns else 0
    avail_pct = avail_count / len(df) * 100 if len(df) else 0
    with c1:
        kpi_card("Total Vehicles", f"{len(df):,}", f"{pct:.1f}% of source market", "car-front", "up")
    with c2:
        kpi_card("Total Brands", f"{df['Brand'].nunique():,}", "Distinct manufacturers", "building-2", "neutral")
    with c3:
        kpi_card("Available Now", f"{avail_count:,}", f"{avail_pct:.1f}% available", "circle-check", "up")
    with c4:
        kpi_card("Average Price", format_currency(df["Price"].mean()), "Across all vehicle types", "indian-rupee", "neutral")

    c5, c6, c7, c8 = st.columns(4)
    with c5:
        kpi_card("Average Battery", format_metric(df["Battery Capacity kWh"].mean(), "kWh", 1), "Pack capacity", "battery-charging", "neutral")
    with c6:
        kpi_card("Average City Range", format_metric(df["Range City km"].mean(), "km"), "Urban driving range", "route", "up")
    with c7:
        kpi_card("Average Top Speed", format_metric(df["Top Speed kmph"].mean(), "km/h"), "Performance baseline", "gauge", "neutral")
    with c8:
        kpi_card("Average Motor Power", format_metric(df["Motor Power Kw"].mean(), "kW", 1), "Across available records", "settings-2", "neutral")

    section_header("Market Signals", "A few high-value signals surfaced directly from the completed analysis.", "KEY INSIGHTS")
    i1, i2, i3 = st.columns(3)
    with i1:
        st.markdown(f'''<div class="ev-insight" style="min-height:96px"><div>{get_icon('battery-charging',18,'var(--ev-primary)',2)}</div><div><span class="ev-insight-label">Battery ↔ City Range</span><div style="font-size:22px;font-weight:800;color:var(--ev-lime)">0.951</div><div>Very strong positive correlation in the analyzed dataset.</div></div></div>''', unsafe_allow_html=True)
    with i2:
        st.markdown(f'''<div class="ev-insight" style="min-height:96px;border-left-color:var(--ev-blue)"><div>{get_icon('activity',18,'var(--ev-blue)',2)}</div><div><span class="ev-insight-label">Vehicle Mix</span><div style="font-size:22px;font-weight:800;color:var(--ev-blue)">{df['Vehicle Type'].mode().iat[0] if 'Vehicle Type' in df.columns and not df['Vehicle Type'].mode().empty else 'N/A'}</div><div>Most common vehicle type in the current dataset.</div></div></div>''', unsafe_allow_html=True)
    with i3:
        st.markdown(f'''<div class="ev-insight" style="min-height:96px;border-left-color:var(--ev-amber)"><div>{get_icon('trending-up',18,'var(--ev-amber)',2)}</div><div><span class="ev-insight-label">Market Availability</span><div style="font-size:22px;font-weight:800;color:var(--ev-amber)">{avail_pct:.1f}%</div><div>Share of vehicles currently marked Available.</div></div></div>''', unsafe_allow_html=True)

    section_header("What to Explore Next", "Move from the executive picture into deeper analytical and decision-support views.", "NEXT STEP")
    n1, n2, n3 = st.columns(3)
    cards = [
        ("EV Analytics", "Price, battery, range, performance and charging analysis.", "chart-no-axes-combined", "var(--ev-blue)"),
        ("Business Analysis", "Twenty decision-oriented questions with ranked recommendations.", "briefcase-business", "var(--ev-primary)"),
        ("EV Explorer", "Search and inspect individual vehicles and specifications.", "search", "var(--ev-violet)"),
    ]
    for col, (title, desc, icon, color) in zip((n1, n2, n3), cards):
        with col:
            st.markdown(f'''<div class="ev-kpi-card" style="min-height:130px; border-color:{color}33">
                <div class="ev-icon-box" style="background:{color}14; border-color:{color}33">{get_icon(icon,18,color,2)}</div>
                <div style="margin-top:16px;color:#fff;font-size:16px;font-weight:750;letter-spacing:-0.02em">{html.escape(title)}</div>
                <div style="margin-top:4px;color:var(--ev-text-muted);font-size:13px;line-height:1.5">{html.escape(desc)}</div>
            </div>''', unsafe_allow_html=True)
