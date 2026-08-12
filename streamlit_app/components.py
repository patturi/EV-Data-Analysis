import streamlit as st
from streamlit_app.icons import get_icon

def kpi_card(title, value, subtext="", icon_name="activity", trend="up"):
    """Premium KPI Card with SVG Icon and Tailwind-style styling."""
    icon_svg = get_icon(icon_name, size=22, color="var(--ev-text-muted)", stroke=2)
    
    trend_color = "var(--ev-primary)" if trend == "up" else "var(--ev-danger)" if trend == "down" else "var(--ev-text-muted)"
    trend_icon = get_icon("trending-up" if trend == "up" else "trending-down" if trend == "down" else "activity", size=14, color=trend_color)
    
    html = f"""
<div class="ev-kpi-card" style="background-color: var(--ev-surface); border: 1px solid var(--ev-border-subtle); border-radius: var(--ev-radius-xl); padding: var(--ev-space-6); box-shadow: var(--ev-shadow-sm); display: flex; flex-direction: column; justify-content: space-between; height: 100%; transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1); cursor: default;" 
onmouseover="this.style.borderColor='var(--ev-primary)'; this.style.transform='translateY(-2px)'; this.style.boxShadow='var(--ev-shadow-lg)';" 
onmouseout="this.style.borderColor='var(--ev-border-subtle)'; this.style.transform='translateY(0)'; this.style.boxShadow='var(--ev-shadow-sm)';">
    <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: var(--ev-space-4);">
        <div style="font-size: 0.8rem; font-weight: 600; color: var(--ev-text-muted); text-transform: uppercase; letter-spacing: 0.05em;">
            {title}
        </div>
        <div style="display: flex; align-items: center; justify-content: center; width: 32px; height: 32px; border-radius: var(--ev-radius-md); background-color: var(--ev-surface-elevated); border: 1px solid var(--ev-border);">
            {icon_svg}
        </div>
    </div>
    <div>
        <div style="font-size: 2rem; font-weight: 700; color: var(--ev-text); line-height: 1.2; margin-bottom: var(--ev-space-2); letter-spacing: -0.02em;">
            {value}
        </div>
        <div style="font-size: 0.85rem; font-weight: 500; color: var(--ev-text-secondary); display: flex; align-items: center; gap: var(--ev-space-2);">
            {trend_icon} <span style="color: {trend_color}">{subtext}</span>
        </div>
    </div>
</div>
"""
    st.markdown(html, unsafe_allow_html=True)

def chart_container(title, description, icon_name="bar-chart"):
    """Premium container header for charts."""
    icon_svg = get_icon(icon_name, size=20, color="var(--ev-primary)")
    html = f"""
<div style="background-color: var(--ev-surface); border: 1px solid var(--ev-border-subtle); border-radius: var(--ev-radius-xl) var(--ev-radius-xl) 0 0; padding: var(--ev-space-6) var(--ev-space-6) 0 var(--ev-space-6); display: flex; align-items: flex-start; gap: var(--ev-space-3);">
    <div style="display: flex; align-items: center; justify-content: center; width: 40px; height: 40px; border-radius: var(--ev-radius-md); background: rgba(16, 185, 129, 0.1); border: 1px solid rgba(16, 185, 129, 0.2);">
        {icon_svg}
    </div>
    <div>
        <h3 style="margin: 0 0 var(--ev-space-1) 0; font-size: 1.1rem; color: var(--ev-text); font-weight: 600;">{title}</h3>
        <p style="margin: 0; font-size: 0.85rem; color: var(--ev-text-muted);">{description}</p>
    </div>
</div>
"""
    st.markdown(html, unsafe_allow_html=True)

def chart_footer(insight_text):
    """Insight callout placed below charts."""
    icon_svg = get_icon("sparkles", size=16, color="var(--ev-teal)")
    html = f"""
<div style="background-color: var(--ev-surface); border: 1px solid var(--ev-border-subtle); border-top: none; border-radius: 0 0 var(--ev-radius-xl) var(--ev-radius-xl); padding: var(--ev-space-4) var(--ev-space-6); box-shadow: var(--ev-shadow-sm);">
    <div style="background-color: var(--ev-surface-elevated); border-radius: var(--ev-radius-md); padding: var(--ev-space-3) var(--ev-space-4); display: flex; align-items: flex-start; gap: var(--ev-space-3); border-left: 3px solid var(--ev-teal);">
        <div style="margin-top: 2px;">{icon_svg}</div>
        <div style="font-size: 0.85rem; color: var(--ev-text-secondary); line-height: 1.5;">
            <strong style="color: var(--ev-text); font-weight: 600; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.05em; display: block; margin-bottom: 2px;">Key Insight</strong>
            {insight_text}
        </div>
    </div>
</div>
<div style="margin-bottom: var(--ev-space-8);"></div>
"""
    st.markdown(html, unsafe_allow_html=True)

def apply_ev_plotly_theme(fig):
    """Standardizes Plotly charts to perfectly match the dark SaaS theme."""
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter, sans-serif", color="#CBD5E1", size=12),
        margin=dict(t=30, l=10, r=10, b=10),
        xaxis=dict(
            showgrid=False,
            zeroline=False,
            showline=False,
            title_font=dict(size=12, color="#94A3B8"),
            tickfont=dict(color="#94A3B8")
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="#1F2937",
            zeroline=False,
            showline=False,
            title_font=dict(size=12, color="#94A3B8"),
            tickfont=dict(color="#94A3B8")
        ),
        hoverlabel=dict(
            bgcolor="#1E293B",
            font_size=13,
            font_family="Inter, sans-serif",
            bordercolor="#334155"
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(color="#CBD5E1")
        ),
        colorway=["#10B981", "#3B82F6", "#8B5CF6", "#F59E0B", "#14B8A6", "#EC4899"]
    )
    return fig

def insight_card(title, metric, text, icon_name="activity", color="var(--ev-primary)"):
    """Large standalone insight component."""
    icon_svg = get_icon(icon_name, size=24, color=color)
    html = f"""
<div style="background-color: var(--ev-surface); border-left: 4px solid {color}; border-radius: var(--ev-radius-lg); padding: var(--ev-space-6); margin: var(--ev-space-4) 0; box-shadow: var(--ev-shadow-md); transition: all 0.3s ease;"
onmouseover="this.style.transform='translateX(4px)'; this.style.boxShadow='var(--ev-shadow-lg)';" onmouseout="this.style.transform='translateX(0)'; this.style.boxShadow='var(--ev-shadow-md)';">
    <div style="display: flex; align-items: center; gap: var(--ev-space-3); margin-bottom: var(--ev-space-2);">
        <div>{icon_svg}</div>
        <div style="font-size: 0.75rem; color: var(--ev-text-muted); text-transform: uppercase; font-weight: 700; letter-spacing: 0.05em;">{title}</div>
    </div>
    <div style="font-size: 1.75rem; color: {color}; font-weight: 700; margin-bottom: var(--ev-space-2); letter-spacing: -0.02em;">{metric}</div>
    <div style="font-size: 0.95rem; color: var(--ev-text-secondary); line-height: 1.5;">{text}</div>
</div>
"""
    st.markdown(html, unsafe_allow_html=True)
