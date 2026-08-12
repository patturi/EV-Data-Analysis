import streamlit as st
import plotly.express as px
from streamlit_app_updated.streamlit_app.components import page_header, section_header, recommendation_card, insight_card, chart_container, chart_footer, apply_ev_plotly_theme, kpi_card
from streamlit_app_updated.streamlit_app.formatters import format_currency, format_metric, format_score

COLOR_MAP = {"Car":"#10B981", "Scooter":"#3B82F6", "Bike":"#8B5CF6"}


def _col(df, *names):
    for name in names:
        if name in df.columns:
            return name
    return None


def _plot(fig, height=340):
    fig = apply_ev_plotly_theme(fig)
    fig.update_layout(height=height)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False, "responsive": True})


def _top(df, score_col):
    if not score_col or df.empty:
        return None
    d = df.dropna(subset=[score_col]).sort_values(score_col, ascending=False)
    return d.iloc[0] if not d.empty else None


def render_business_dashboard(df, b_df):
    page_header(
        "Business Intelligence",
        "Decision-support views built from the completed 20-question EV business analysis.",
        "EV DECISION SUPPORT",
        "trophy",
    )
    if df.empty or b_df.empty:
        st.warning("No data available for the selected filters.")
        return

    # Work on a copy so dashboard-only derived columns never mutate the caller's dataframe.
    data = b_df.copy()
    score_overall = _col(data, "Overall Score", "Overall_Score", "OverallScore")
    score_value = _col(data, "Overall Value Score", "Value_Score", "Value Score")
    score_city = _col(data, "City Value Score", "City_Value_Score", "City Value Score")
    score_perf = _col(data, "Performance Score", "Performance_Score", "Performance Score")
    score_long = _col(data, "Long Distance Score", "Long_Distance_Score", "Long Distance Score")

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Executive Summary", "Affordability & Value", "Range & Battery", "Performance", "Charging & Travel", "Overall Ranking"
    ])

    with tab1:
        section_header("Executive Decision Summary", "The strongest current recommendations surfaced by the analytical scoring model.", "BUSINESS OVERVIEW")
        top = _top(data, score_overall)
        if top is not None:
            score = top[score_overall]
            recommendation_card("Top Overall Recommendation", str(top.get("Model", "EV")), f"{top.get('Brand','')} • {top.get('Vehicle Type','')} • {format_currency(top.get('Price'))}", format_score(score), "var(--ev-primary)", "crown")
        c1,c2,c3,c4=st.columns(4)
        with c1: kpi_card("Affordable Leader", str(_top(data, score_value).get("Model", "N/A")) if _top(data, score_value) is not None else "N/A", "Highest value score", "indian-rupee", "up")
        with c2: kpi_card("City Leader", str(_top(data, score_city).get("Model", "N/A")) if _top(data, score_city) is not None else "N/A", "Highest city value", "map-pin", "up")
        with c3: kpi_card("Performance Leader", str(_top(data, score_perf).get("Model", "N/A")) if _top(data, score_perf) is not None else "N/A", "Highest performance score", "gauge", "up")
        with c4: kpi_card("Long-Distance Leader", str(_top(data, score_long).get("Model", "N/A")) if _top(data, score_long) is not None else "N/A", "Highest travel score", "route", "up")
        if score_overall:
            c1,c2=st.columns(2)
            with c1:
                chart_container("Overall EV Ranking", "Top vehicles by the project's overall score", "trophy")
                d=data.dropna(subset=[score_overall]).sort_values(score_overall,ascending=False).head(10)
                fig=px.bar(d,x=score_overall,y="Model",orientation="h",color="Vehicle Type",color_discrete_map=COLOR_MAP)
                fig.update_layout(yaxis={"categoryorder":"total ascending"},xaxis_title="Overall Score",yaxis_title="")
                _plot(fig); chart_footer("The ranking uses the project's existing overall scoring methodology.")
            with c2:
                insight_card("Decision Lens", "20 Questions", "The business layer translates the cleaned EV dataset into affordability, range, efficiency, performance, charging, travel and overall recommendation views.", "sparkles", "var(--ev-blue)")
                if score_overall:
                    chart_container("Score Distribution", "How overall scores are distributed", "chart")
                    fig=px.histogram(data,x=score_overall,nbins=18,color="Vehicle Type",color_discrete_map=COLOR_MAP)
                    fig.update_layout(xaxis_title="Overall Score",yaxis_title="Vehicles")
                    _plot(fig,300); chart_footer("Use the distribution to see how tightly grouped the strongest recommendations are.")

    with tab2:
        section_header("Affordability & Value", "Answer the questions around price, value-for-money and price efficiency.", "QUESTIONS 1, 4, 6, 7, 10")
        if score_value:
            top=_top(data,score_value)
            if top is not None: recommendation_card("Best Overall Value", str(top.get("Model","EV")), f"{top.get('Brand','')} • {format_currency(top.get('Price'))} • {format_metric(top.get('Range City km'),'km')}", format_score(top[score_value]), "var(--ev-primary)", "indian-rupee")
            c1,c2=st.columns(2)
            with c1:
                chart_container("Best Value EVs", "Highest overall value score", "trending-up")
                d=data.dropna(subset=[score_value]).sort_values(score_value,ascending=False).head(10)
                fig=px.bar(d,x=score_value,y="Model",orientation="h",color="Vehicle Type",color_discrete_map=COLOR_MAP)
                fig.update_layout(yaxis={"categoryorder":"total ascending"},xaxis_title="Value Score",yaxis_title="")
                _plot(fig); chart_footer("Higher scores indicate stronger value under the project's existing scoring weights.")
            with c2:
                chart_container("Price vs Value", "Value score against purchase price", "indian-rupee")
                d=data.dropna(subset=[score_value,"Price"])
                fig=px.scatter(d,x="Price",y=score_value,color="Vehicle Type",color_discrete_map=COLOR_MAP,hover_name="Model",log_x=True)
                fig.update_layout(xaxis_title="Price (₹, log scale)",yaxis_title="Value Score")
                _plot(fig); chart_footer("This view helps identify vehicles that combine lower cost with stronger analytical value.")

    with tab3:
        section_header("Range & Battery", "Compare the vehicles that deliver the strongest range and energy efficiency.", "QUESTIONS 2, 3, 5, 8, 9")
        c1,c2=st.columns(2)
        with c1:
            chart_container("Top City Range", "Longest reported city range", "route")
            d=data.dropna(subset=["Range City km"]).sort_values("Range City km",ascending=False).head(10)
            fig=px.bar(d,x="Range City km",y="Model",orientation="h",color="Vehicle Type",color_discrete_map=COLOR_MAP)
            fig.update_layout(yaxis={"categoryorder":"total ascending"},xaxis_title="City Range (km)",yaxis_title="")
            _plot(fig); chart_footer("Highest city-range vehicles are concentrated in the car segment.")
        with c2:
            chart_container("Range per kWh", "Battery efficiency leaders", "battery-charging")
            d=data.dropna(subset=["Range per kWh"]).sort_values("Range per kWh",ascending=False).head(10)
            fig=px.bar(d,x="Range per kWh",y="Model",orientation="h",color="Vehicle Type",color_discrete_map=COLOR_MAP)
            fig.update_layout(yaxis={"categoryorder":"total ascending"},xaxis_title="km/kWh",yaxis_title="")
            _plot(fig); chart_footer("This metric rewards range achieved from each kWh of battery capacity.")
        insight_card("Battery–Range Relationship", "0.951", "The completed analysis found a very strong positive correlation between battery capacity and city range.", "battery-charging", "var(--ev-primary)")

    with tab4:
        section_header("Performance & Power", "Identify the fastest and most powerful EVs and the strongest performance value.", "QUESTIONS 12, 13, 14, 15")
        c1,c2=st.columns(2)
        with c1:
            chart_container("Top Speed", "Highest reported top speeds", "gauge")
            d=data.dropna(subset=["Top Speed kmph"]).sort_values("Top Speed kmph",ascending=False).head(10)
            fig=px.bar(d,x="Top Speed kmph",y="Model",orientation="h",color="Vehicle Type",color_discrete_map=COLOR_MAP)
            fig.update_layout(yaxis={"categoryorder":"total ascending"},xaxis_title="km/h",yaxis_title="")
            _plot(fig); chart_footer("Top speed is a performance metric and should be considered alongside price and range.")
        with c2:
            chart_container("Motor Power", "Highest reported motor power", "zap")
            d=data.dropna(subset=["Motor Power Kw"]).sort_values("Motor Power Kw",ascending=False).head(10)
            fig=px.bar(d,x="Motor Power Kw",y="Model",orientation="h",color="Vehicle Type",color_discrete_map=COLOR_MAP)
            fig.update_layout(yaxis={"categoryorder":"total ascending"},xaxis_title="kW",yaxis_title="")
            _plot(fig); chart_footer("The highest-power vehicles are concentrated among premium performance models.")

    with tab5:
        section_header("Charging & Travel", "Combine charging time with range to evaluate practical travel use cases.", "QUESTIONS 16, 17, 18, 19")
        c1,c2=st.columns(2)
        with c1:
            chart_container("Fastest 0–100% Charging", "Shortest reported full-charge time", "calendar-clock")
            d=data.dropna(subset=["Charging Time 0 100 Hr"]).sort_values("Charging Time 0 100 Hr").head(10)
            fig=px.bar(d,x="Charging Time 0 100 Hr",y="Model",orientation="h",color="Vehicle Type",color_discrete_map=COLOR_MAP)
            fig.update_layout(yaxis={"categoryorder":"total descending"},xaxis_title="Hours",yaxis_title="")
            _plot(fig); chart_footer("Lower charging time means less time required for a reported 0–100% charge.")
        with c2:
            chart_container("Long-Distance Leaders", "Highest combined city/highway travel score", "route")
            if score_long:
                d=data.dropna(subset=[score_long]).sort_values(score_long,ascending=False).head(10)
                fig=px.bar(d,x=score_long,y="Model",orientation="h",color="Vehicle Type",color_discrete_map=COLOR_MAP)
                fig.update_layout(yaxis={"categoryorder":"total ascending"},xaxis_title="Long Distance Score",yaxis_title="")
                _plot(fig); chart_footer("The existing project score combines highway and city range for travel-oriented comparison.")
            else:
                st.info("Long-distance score is not available in the supplied business-analysis table.")

    with tab6:
        section_header("Overall EV Ranking", "The final decision-support view for the project's 20 business questions.", "QUESTION 20")
        if not score_overall:
            st.info("Overall score is not available in the supplied business-analysis table.")
            return
        d=data.dropna(subset=[score_overall]).sort_values(score_overall,ascending=False).head(15).copy()
        table_cols=[c for c in ["Brand","Model","Vehicle Type","Price","Battery Capacity kWh","Range City km","Top Speed kmph",score_overall] if c in d.columns]
        table=d[table_cols].copy()
        if "Price" in table.columns: table["Price"]=table["Price"].map(format_currency)
        if score_overall in table.columns: table[score_overall]=table[score_overall].map(lambda x: f"{x:.4f}")
        st.dataframe(table,use_container_width=True,hide_index=True,height=500)
        st.caption("Scores shown here are the existing project calculations; this page does not alter the analytical methodology.")
