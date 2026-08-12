import html
import streamlit as st
from streamlit_app_updated.streamlit_app.icons import get_icon


def _safe(value):
    return html.escape(str(value))


def page_header(title, subtitle, eyebrow="EV MARKET INTELLIGENCE", icon="sparkles"):
    icon_svg = get_icon(icon, size=14, color="var(--ev-primary)", stroke=2.2)
    st.markdown(
        f'''<div class="ev-shell-header">
            <div class="ev-eyebrow">{icon_svg}<span>{_safe(eyebrow)}</span></div>
            <div class="ev-page-title">{_safe(title)}</div>
            <div class="ev-page-subtitle">{_safe(subtitle)}</div>
        </div>''',
        unsafe_allow_html=True,
    )


def section_header(title, description="", kicker="ANALYTICS"):
    st.markdown(
        f'''<div class="ev-section-head">
            <div>
                <div class="ev-section-kicker">{_safe(kicker)}</div>
                <div class="ev-section-title">{_safe(title)}</div>
                {f'<div class="ev-section-desc">{_safe(description)}</div>' if description else ''}
            </div>
        </div>''',
        unsafe_allow_html=True,
    )


def kpi_card(title, value, subtext="", icon_name="activity", trend="neutral"):
    icon_svg = get_icon(icon_name, size=18, color="var(--ev-primary)", stroke=2.1)
    trend_name = "trending-up" if trend == "up" else "trending-down" if trend == "down" else "activity"
    trend_color = "var(--ev-primary)" if trend == "up" else "var(--ev-danger)" if trend == "down" else "var(--ev-text-muted)"
    trend_svg = get_icon(trend_name, size=13, color=trend_color, stroke=2)
    st.markdown(
        f'''<div class="ev-kpi-card">
            <div class="ev-kpi-top">
                <div class="ev-kpi-label">{_safe(title)}</div>
                <div class="ev-icon-box">{icon_svg}</div>
            </div>
            <div class="ev-kpi-value">{_safe(value)}</div>
            <div class="ev-kpi-sub">{trend_svg}<span style="color:{trend_color}">{_safe(subtext)}</span></div>
        </div>''',
        unsafe_allow_html=True,
    )


def chart_container(title, description="", icon_name="bar-chart"):
    icon_svg = get_icon(icon_name, size=17, color="var(--ev-blue)", stroke=2.1)
    st.markdown(
        f'''<div class="ev-chart-head">
            <div class="ev-chart-icon">{icon_svg}</div>
            <div><div class="ev-chart-title">{_safe(title)}</div>
            <div class="ev-chart-description">{_safe(description)}</div></div>
        </div>
        <div class="ev-chart-body">''',
        unsafe_allow_html=True,
    )


def chart_footer(insight_text):
    icon_svg = get_icon("sparkles", size=14, color="var(--ev-primary)", stroke=2)
    st.markdown(
        f'''</div><div class="ev-chart-foot"><div class="ev-insight">
            <div>{icon_svg}</div><div><span class="ev-insight-label">Key insight</span>{_safe(insight_text)}</div>
        </div></div><div style="height:16px"></div>''',
        unsafe_allow_html=True,
    )


def insight_card(title, metric, text, icon_name="activity", color="var(--ev-primary)"):
    icon_svg = get_icon(icon_name, size=18, color=color, stroke=2.1)
    st.markdown(
        f'''<div class="ev-insight" style="border-left-color:{color}; margin:0 0 16px; min-height:100px;">
            <div style="padding-top:2px">{icon_svg}</div>
            <div style="flex:1"><span class="ev-insight-label">{_safe(title)}</span>
                <div style="font-size:22px;line-height:1.1;font-weight:800;color:{color};margin:5px 0 7px">{_safe(metric)}</div>
                <div>{_safe(text)}</div>
            </div>
        </div>''',
        unsafe_allow_html=True,
    )


def recommendation_card(category, name, metric_text, score=None, color="var(--ev-primary)", icon="award"):
    icon_svg = get_icon(icon, size=24, color=color, stroke=2)
    score_html = f'<div class="ev-reco-score"><strong>{_safe(score)}</strong><span>overall score</span></div>' if score is not None else ''
    st.markdown(
        f'''<div class="ev-reco" style="border-color:{color}33">
            <div class="ev-reco-grid">
                <div>
                    <div class="ev-reco-kicker">{icon_svg} &nbsp; {_safe(category)}</div>
                    <div class="ev-reco-name">{_safe(name)}</div>
                    <div class="ev-reco-meta">{_safe(metric_text)}</div>
                </div>
                {score_html}
            </div>
        </div>''',
        unsafe_allow_html=True,
    )


def badge(text, tone="green"):
    cls = {"green": "ev-badge-green", "blue": "ev-badge-blue", "orange": "ev-badge-orange"}.get(tone, "")
    return f'<span class="ev-badge {cls}">{_safe(text)}</span>'


def apply_ev_plotly_theme(fig):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", color="#CBD5E1", size=11),
        margin=dict(t=48, l=16, r=16, b=24),
        hoverlabel=dict(bgcolor="#142238", bordercolor="#334155", font=dict(family="Inter, sans-serif", color="#F8FAFC", size=12)),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(color="#CBD5E1", size=10)),
        colorway=["#22C55E", "#38BDF8", "#8B5CF6", "#F59E0B", "#EF4444", "#16A34A"],
        hovermode="closest",
    )
    
    axis_config = dict(
        showline=False,
        zeroline=False,
        gridcolor="rgba(148,163,184,.10)",
        tickfont=dict(color="#8EA0B8", size=10),
        title_font=dict(color="#8EA0B8", size=10)
    )
    
    fig.update_xaxes(**axis_config)
    fig.update_yaxes(**axis_config)
    
    return fig
