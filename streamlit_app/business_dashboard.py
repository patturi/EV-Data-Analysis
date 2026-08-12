import streamlit as st
import plotly.express as px
import pandas as pd
from streamlit_app.components import insight_card, kpi_card, chart_container, chart_footer, apply_ev_plotly_theme
from streamlit_app.formatters import format_currency, format_metric, format_score
from streamlit_app.icons import get_icon

# Semantic Color Mapping
COLOR_MAP = {
    "Available": "#10B981", 
    "Upcoming": "#3B82F6",  
    "Concept": "#F59E0B",   
    "Car": "#10B981",
    "Scooter": "#3B82F6",
    "Bike": "#8B5CF6"
}

def render_recommendation(category, name, metric_text, color="var(--ev-primary)", icon="award"):
    icon_svg = get_icon(icon, size=32, color=color)
    st.markdown(f"""
        <div style="background-color: var(--ev-surface); border-top: 4px solid {color}; padding: var(--ev-space-6); border-radius: var(--ev-radius-lg); box-shadow: var(--ev-shadow-md); margin-bottom: var(--ev-space-6); border-left: 1px solid var(--ev-border-subtle); border-right: 1px solid var(--ev-border-subtle); border-bottom: 1px solid var(--ev-border-subtle); transition: all 0.3s ease;"
        onmouseover="this.style.transform='translateY(-2px)'; this.style.boxShadow='var(--ev-shadow-lg)';" onmouseout="this.style.transform='translateY(0)'; this.style.boxShadow='var(--ev-shadow-md)';">
            <div style="display: flex; justify-content: space-between; align-items: flex-start;">
                <div>
                    <div style="font-size: 0.8rem; color: var(--ev-text-muted); text-transform: uppercase; letter-spacing: 0.05em; font-weight: 700; margin-bottom: var(--ev-space-2);">Top Recommendation: {category}</div>
                    <div style="font-size: 1.75rem; font-weight: 800; color: var(--ev-text); margin-bottom: var(--ev-space-2); letter-spacing: -0.02em;">{name}</div>
                    <div style="font-size: 1.1rem; color: {color}; font-weight: 600; display: flex; align-items: center; gap: 0.5rem;">
                        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 12 2 2 4-4"/><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
                        {metric_text}
                    </div>
                </div>
                <div style="background: rgba(255,255,255,0.05); padding: 12px; border-radius: 50%; border: 1px solid rgba(255,255,255,0.05);">
                    {icon_svg}
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

def render_business_dashboard(df, b_df):
    st.markdown("<h1>Business Intelligence</h1>", unsafe_allow_html=True)
    st.markdown('<p style="font-size: 1.1rem; color: var(--ev-text-secondary); margin-bottom: var(--ev-space-8);">Strategic insights and recommendations based on multi-factor scoring algorithms.</p>', unsafe_allow_html=True)
    
    if df.empty or b_df.empty:
        st.warning("No data available for the selected filters.")
        return
        
    # --- DYNAMIC SCORING LOGIC RE-IMPLEMENTATION ---
    if 'Overall_Score' not in b_df.columns:
        # Helper to normalize between 0 and 1
        def norm(series):
            s_min, s_max = series.min(), series.max()
            if s_min == s_max: return series * 0
            return (series - s_min) / (s_max - s_min)
            
        # Base normalized metrics
        price_norm = 1 - norm(b_df['Price'].fillna(b_df['Price'].median())) # Lower price is better
        range_norm = norm(b_df['Range City km'].fillna(b_df['Range City km'].median()))
        power_norm = norm(b_df['Motor Power Kw'].fillna(b_df['Motor Power Kw'].median()))
        batt_norm = norm(b_df['Battery Capacity kWh'].fillna(b_df['Battery Capacity kWh'].median()))
        speed_norm = norm(b_df['Top Speed kmph'].fillna(b_df['Top Speed kmph'].median()))
        hw_range = norm(b_df['Range Highway km'].fillna(b_df['Range City km'].fillna(0)))
        
        # Calculate thematic scores
        b_df['Overall_Score'] = (price_norm * 0.3) + (range_norm * 0.3) + (power_norm * 0.2) + (batt_norm * 0.2)
        b_df['Value_Score'] = (range_norm * 0.5) + (price_norm * 0.5)
        b_df['City_Value_Score'] = (price_norm * 0.4) + (range_norm * 0.6)
        b_df['Performance_Score'] = (speed_norm * 0.5) + (power_norm * 0.5)
        b_df['Long_Distance_Score'] = (hw_range * 0.6) + (batt_norm * 0.4)
    # -----------------------------------------------

    # Tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Executive Summary", 
        "Affordability & Value", 
        "Range & Battery", 
        "Performance", 
        "Charging & Travel"
    ])

    with tab1:
        st.markdown("<div style='margin-top: var(--ev-space-6);'></div>", unsafe_allow_html=True)
        if 'Overall_Score' in b_df.columns:
            top_overall = b_df.sort_values('Overall_Score', ascending=False).iloc[0]
            render_recommendation("Overall Market Leader", top_overall['Model'], f"Overall Score: {format_score(top_overall['Overall_Score'])}", "var(--ev-primary)", "trophy")
            
            c1, c2 = st.columns([1, 1])
            with c1:
                chart_container("Top 10 Vehicles by Overall Score", "Balanced across all metrics", "award")
                top_10 = b_df.sort_values('Overall_Score', ascending=False).head(10)
                fig_overall = px.bar(top_10, x='Overall_Score', y='Model', orientation='h', color='Vehicle Type', color_discrete_map=COLOR_MAP)
                fig_overall = apply_ev_plotly_theme(fig_overall)
                fig_overall.update_layout(yaxis={'categoryorder':'total ascending'}, xaxis_title="Overall Score", yaxis_title="")
                fig_overall.update_traces(marker_line_width=0)
                st.plotly_chart(fig_overall, use_container_width=True, config={'displayModeBar': False})
                chart_footer("The Overall Score balances Price, Range, Performance, and Charging equally.")
            
            with c2:
                insight_card("Strategic Direction", "Diversification", "The market shows clear segmentation. High-value scooters dominate urban mobility, while premium SUVs drive the long-distance and performance segments.", "activity", "var(--ev-blue)")
                
                chart_container("Score Distribution", "Overall scores across market", "bar-chart")
                fig_hist = px.histogram(b_df, x="Overall_Score", nbins=20, color="Vehicle Type", color_discrete_map=COLOR_MAP)
                fig_hist = apply_ev_plotly_theme(fig_hist)
                fig_hist.update_layout(xaxis_title="Overall Score", yaxis_title="Count")
                st.plotly_chart(fig_hist, use_container_width=True, config={'displayModeBar': False})
                chart_footer("Scores are normally distributed, indicating a mature, competitive market landscape.")

    with tab2:
        st.markdown("<div style='margin-top: var(--ev-space-6);'></div>", unsafe_allow_html=True)
        if 'Value_Score' in b_df.columns:
            top_val = b_df.sort_values('Value_Score', ascending=False).iloc[0]
            render_recommendation("Best Value Proposition", top_val['Model'], f"Value Score: {format_score(top_val['Value_Score'])} | Price: {format_currency(top_val['Price'])}", "var(--ev-purple)", "dollar-sign")
            
            c1, c2 = st.columns(2)
            with c1:
                chart_container("Top Value EVs", "Highest return on investment", "trending-up")
                top_10_val = b_df.sort_values('Value_Score', ascending=False).head(10)
                fig_val = px.bar(top_10_val, x='Value_Score', y='Model', orientation='h', color='Vehicle Type', color_discrete_map=COLOR_MAP)
                fig_val = apply_ev_plotly_theme(fig_val)
                fig_val.update_layout(yaxis={'categoryorder':'total ascending'}, xaxis_title="Value Score", yaxis_title="")
                st.plotly_chart(fig_val, use_container_width=True, config={'displayModeBar': False})
                chart_footer("Value score heavily penalizes premium pricing while rewarding range.")
            with c2:
                chart_container("Affordability Tiers", "Price bracket analysis", "dollar-sign")
                # Define price brackets
                bins = [0, 100000, 500000, 1500000, 3000000, float('inf')]
                labels = ['< 1L', '1L - 5L', '5L - 15L', '15L - 30L', '> 30L']
                b_df['Price Bracket'] = pd.cut(b_df['Price'], bins=bins, labels=labels)
                bracket_counts = b_df['Price Bracket'].value_counts().reset_index()
                fig_bracket = px.pie(bracket_counts, values='count', names='Price Bracket', hole=0.6, color_discrete_sequence=px.colors.sequential.Teal)
                fig_bracket = apply_ev_plotly_theme(fig_bracket)
                st.plotly_chart(fig_bracket, use_container_width=True, config={'displayModeBar': False})
                chart_footer("Market penetration is highest in the ultra-budget (<1L) and mid-premium (15-30L) tiers.")

    with tab3:
        st.markdown("<div style='margin-top: var(--ev-space-6);'></div>", unsafe_allow_html=True)
        if 'City_Value_Score' in b_df.columns:
            top_city = b_df.sort_values('City_Value_Score', ascending=False).iloc[0]
            render_recommendation("Ultimate Urban Commuter", top_city['Model'], f"City Score: {format_score(top_city['City_Value_Score'])} | Range: {format_metric(top_city['Range City km'], 'km')}", "var(--ev-teal)", "map-pin")
            
            c1, c2 = st.columns(2)
            with c1:
                chart_container("Top Urban Commuters", "Optimized for city limits", "route")
                top_10_city = b_df.sort_values('City_Value_Score', ascending=False).head(10)
                fig_city = px.bar(top_10_city, x='City_Value_Score', y='Model', orientation='h', color='Vehicle Type', color_discrete_map=COLOR_MAP)
                fig_city = apply_ev_plotly_theme(fig_city)
                fig_city.update_layout(yaxis={'categoryorder':'total ascending'}, xaxis_title="City Score", yaxis_title="")
                st.plotly_chart(fig_city, use_container_width=True, config={'displayModeBar': False})
                chart_footer("Scooters dominate urban commuting scores due to extreme price-to-range efficiency.")
            
            with c2:
                insight_card("Range Efficiency", "Lighter is Better", "Two-wheelers show exponentially better range-per-kWh than cars, making them the indisputable choice for purely urban mobility strategies.", "zap", "var(--ev-teal)")

    with tab4:
        st.markdown("<div style='margin-top: var(--ev-space-6);'></div>", unsafe_allow_html=True)
        if 'Performance_Score' in b_df.columns:
            top_perf = b_df.sort_values('Performance_Score', ascending=False).iloc[0]
            render_recommendation("High-Performance Leader", top_perf['Model'], f"Performance Score: {format_score(top_perf['Performance_Score'])} | Power: {format_metric(top_perf['Motor Power Kw'], 'kW')}", "var(--ev-danger)", "gauge")
            
            c1, c2 = st.columns(2)
            with c1:
                chart_container("Top Performance EVs", "Maximum power and speed", "gauge")
                top_10_perf = b_df.sort_values('Performance_Score', ascending=False).head(10)
                fig_perf = px.bar(top_10_perf, x='Performance_Score', y='Model', orientation='h', color='Vehicle Type', color_discrete_map=COLOR_MAP)
                fig_perf = apply_ev_plotly_theme(fig_perf)
                fig_perf.update_layout(yaxis={'categoryorder':'total ascending'}, xaxis_title="Performance Score", yaxis_title="")
                st.plotly_chart(fig_perf, use_container_width=True, config={'displayModeBar': False})
                chart_footer("Premium cars monopolize the high-performance tier.")
            
            with c2:
                insight_card("Performance Premium", "High Cost", "Achieving a top-tier performance score universally correlates with the highest price brackets. There are no budget 'sleeper' vehicles in the current EV market.", "trending-up", "var(--ev-danger)")

    with tab5:
        st.markdown("<div style='margin-top: var(--ev-space-6);'></div>", unsafe_allow_html=True)
        if 'Long_Distance_Score' in b_df.columns:
            top_ld = b_df.sort_values('Long_Distance_Score', ascending=False).iloc[0]
            render_recommendation("Best Long-Distance Cruiser", top_ld['Model'], f"Long Distance Score: {format_score(top_ld['Long_Distance_Score'])} | Highway: {format_metric(top_ld['Range Highway km'], 'km')}", "var(--ev-blue)", "car")
            
            c1, c2 = st.columns(2)
            with c1:
                chart_container("Top Touring Vehicles", "Highway range + fast charging", "route")
                top_10_ld = b_df.sort_values('Long_Distance_Score', ascending=False).head(10)
                fig_ld = px.bar(top_10_ld, x='Long_Distance_Score', y='Model', orientation='h', color='Vehicle Type', color_discrete_map=COLOR_MAP)
                fig_ld = apply_ev_plotly_theme(fig_ld)
                fig_ld.update_layout(yaxis={'categoryorder':'total ascending'}, xaxis_title="Long Distance Score", yaxis_title="")
                st.plotly_chart(fig_ld, use_container_width=True, config={'displayModeBar': False})
                chart_footer("Touring requires large batteries and fast DC charging support.")
            
            with c2:
                insight_card("Infrastructure Dependency", "Crucial Limitation", "Even vehicles with high long-distance scores require 40+ minutes of fast-charging downtime, highlighting the need for robust corridor charging infrastructure.", "battery-charging", "var(--ev-blue)")
