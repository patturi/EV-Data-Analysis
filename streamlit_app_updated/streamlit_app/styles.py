import streamlit as st


def apply_custom_styles():
    """Apply the EV Market Intelligence design system to Streamlit."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        :root {
            --ev-bg: #07111f;
            --ev-bg-2: #0b1728;
            --ev-surface: #101d2f;
            --ev-surface-2: #14243a;
            --ev-border: rgba(148, 163, 184, .16);
            --ev-border-strong: rgba(148, 163, 184, .25);
            --ev-text: #f8fafc;
            --ev-text-secondary: #cbd5e1;
            --ev-text-muted: #94a3b8;
            --ev-primary: #22c55e;
            --ev-primary-hover: #4ade80;
            --ev-lime: #a3e635;
            --ev-blue: #38bdf8;
            --ev-violet: #8b5cf6;
            --ev-amber: #f59e0b;
            --ev-danger: #ef4444;
            --ev-radius-sm: 8px;
            --ev-radius-md: 12px;
            --ev-radius-lg: 16px;
            --ev-radius-xl: 20px;
            --ev-radius-2xl: 28px;
            --ev-shadow-sm: 0 8px 30px rgba(0,0,0,.18);
            --ev-shadow-md: 0 16px 40px rgba(0,0,0,.20);
            --ev-shadow-lg: 0 24px 70px rgba(0,0,0,.28);
            --ev-shadow-glow: 0 0 0 1px rgba(34,197,94,.18), 0 18px 50px rgba(34,197,94,.12);
            --ev-space-1: 4px;
            --ev-space-2: 8px;
            --ev-space-3: 12px;
            --ev-space-4: 16px;
            --ev-space-5: 20px;
            --ev-space-6: 24px;
            --ev-space-8: 32px;
            --ev-space-10: 40px;
            --ev-space-12: 48px;
        }

        html, body, [class*="css"], [class*="st-"], * {
            font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif !important;
        }

        .stApp {
            background:
                radial-gradient(circle at 80% -10%, rgba(34,197,94,.08), transparent 30%),
                radial-gradient(circle at 10% 0%, rgba(56,189,248,.06), transparent 25%),
                var(--ev-bg) !important;
            color: var(--ev-text) !important;
        }

        [data-testid="stHeader"] { background: transparent !important; display: none !important; }
        #MainMenu, footer { visibility: hidden; }

        .block-container {
            width: 100% !important;
            max-width: 1560px !important;
            padding: 32px 40px 80px !important;
        }

        h1, h2, h3, h4, h5, h6 {
            color: var(--ev-text) !important;
            font-family: Inter, sans-serif !important;
            letter-spacing: -.025em !important;
        }
        h1 { font-size: 2.15rem !important; line-height: 1.1 !important; font-weight: 800 !important; margin-bottom: 24px !important; }
        h2 { font-size: 1.55rem !important; font-weight: 700 !important; border-bottom: 1px solid var(--ev-border-strong) !important; margin-top: 32px !important; padding-bottom: 8px !important; margin-bottom: 24px !important; }
        h3 { font-size: 1.15rem !important; font-weight: 650 !important; margin-bottom: 16px !important;}

        /* ---------- Streamlit layout ---------- */
        [data-testid="column"] { min-width: 0 !important; }
        [data-testid="stHorizontalBlock"] { gap: 24px !important; align-items: stretch !important; }
        [data-testid="stVerticalBlock"] { gap: 1.25rem !important; }
        [data-testid="stMarkdownContainer"] p { color: var(--ev-text-secondary); }

        /* ---------- Sidebar ---------- */
        [data-testid="stSidebar"] {
            background: var(--ev-bg-2) !important;
            border-right: 1px solid var(--ev-border) !important;
        }
        [data-testid="stSidebar"] > div:first-child {
            padding: 22px 18px 28px !important;
        }
        [data-testid="stSidebar"] [data-testid="stVerticalBlock"] { gap: 12px !important; }
        [data-testid="stSidebar"] .stMarkdown { margin: 0 !important; }

        /* Navigation radio used by the parent app */
        [data-testid="stSidebar"] div[role="radiogroup"] {
            gap: 8px !important;
            background: transparent !important;
        }
        [data-testid="stSidebar"] div[role="radiogroup"] > label {
            min-height: 46px !important;
            padding: 0 16px !important;
            margin: 0 !important;
            border: 1px solid transparent !important;
            border-radius: 12px !important;
            background: transparent !important;
            transition: background .18s ease, border-color .18s ease, transform .18s ease !important;
            display: flex !important;
            align-items: center !important;
        }
        [data-testid="stSidebar"] div[role="radiogroup"] > label:hover {
            background: rgba(255,255,255,.045) !important;
            border-color: var(--ev-border) !important;
            transform: translateX(2px);
        }
        [data-testid="stSidebar"] div[role="radiogroup"] > label[data-checked="true"] {
            background: linear-gradient(90deg, rgba(34,197,94,.15), rgba(34,197,94,.04)) !important;
            border-color: rgba(34,197,94,.20) !important;
            box-shadow: inset 3px 0 0 var(--ev-primary) !important;
        }
        [data-testid="stSidebar"] div[role="radiogroup"] > label p {
            color: var(--ev-text-secondary) !important;
            font-size: .90rem !important;
            font-weight: 600 !important;
        }
        [data-testid="stSidebar"] div[role="radiogroup"] > label[data-checked="true"] p {
            color: #ecfdf5 !important;
        }
        [data-testid="stSidebar"] div[role="radiogroup"] > label > div:first-child {
            display: none !important;
        }

        /* ---------- Widgets ---------- */
        [data-baseweb="select"] > div,
        [data-testid="stTextInput"] input,
        [data-testid="stNumberInput"] input {
            background: var(--ev-surface) !important;
            color: var(--ev-text) !important;
            border: 1px solid var(--ev-border) !important;
            border-radius: 11px !important;
            min-height: 42px !important;
        }
        [data-baseweb="select"] > div:hover,
        [data-testid="stTextInput"] input:focus,
        [data-testid="stNumberInput"] input:focus {
            border-color: rgba(34,197,94,.55) !important;
            box-shadow: 0 0 0 3px rgba(34,197,94,.08) !important;
        }
        [data-testid="stSlider"] [role="slider"] { background: var(--ev-primary) !important; border-color: var(--ev-primary) !important; }
        [data-testid="stSlider"] [data-baseweb="slider"] > div > div:first-child { background: rgba(148,163,184,.20) !important; }
        button[kind="secondary"], button[kind="primary"] {
            border-radius: 11px !important;
            min-height: 42px !important;
            font-weight: 650 !important;
            transition: transform .18s ease, box-shadow .18s ease, border-color .18s ease !important;
        }
        button[kind="secondary"] {
            background: var(--ev-surface-2) !important;
            color: var(--ev-text) !important;
            border: 1px solid var(--ev-border) !important;
        }
        button[kind="secondary"]:hover { border-color: rgba(34,197,94,.45) !important; transform: translateY(-1px); }
        button[kind="primary"] {
            background: linear-gradient(135deg, #22C55E, #16A34A) !important;
            border: 0 !important;
            color: #ffffff !important;
            box-shadow: 0 8px 24px rgba(34,197,94,.18) !important;
        }
        button[kind="primary"]:hover { transform: translateY(-1px); box-shadow: 0 12px 28px rgba(34,197,94,.26) !important; }

        /* ---------- Tabs ---------- */
        [data-baseweb="tab-list"] { gap: 6px !important; border-bottom: 1px solid var(--ev-border) !important; }
        button[data-baseweb="tab"] {
            color: var(--ev-text-muted) !important;
            background: transparent !important;
            border: 0 !important;
            padding: 12px 15px !important;
            font-weight: 650 !important;
        }
        button[data-baseweb="tab"][aria-selected="true"] {
            color: var(--ev-text) !important;
            box-shadow: inset 0 -2px 0 var(--ev-primary) !important;
        }

        /* ---------- Reusable custom components ---------- */
        .ev-shell-header { margin-bottom: 24px; }
        .ev-eyebrow {
            display: inline-flex; align-items: center; gap: 8px;
            padding: 6px 10px; border-radius: 999px;
            color: var(--ev-lime); background: rgba(34,197,94,.09);
            border: 1px solid rgba(34,197,94,.20);
            font-size: 11px; font-weight: 800; letter-spacing: .12em; text-transform: uppercase;
        }
        .ev-page-title { margin: 12px 0 6px; font-size: 34px; line-height: 1.05; font-weight: 800; letter-spacing: -.04em; color: var(--ev-text); }
        .ev-page-subtitle { margin: 0; color: var(--ev-text-muted); font-size: 14px; line-height: 1.65; max-width: 820px; }

        .ev-hero {
            position: relative; overflow: hidden; display: grid; grid-template-columns: 1.1fr .9fr;
            min-height: 350px; margin: 4px 0 28px; border-radius: 26px;
            border: 1px solid var(--ev-border);
            background: linear-gradient(135deg, #07111F 0%, #0B1728 100%);
            box-shadow: var(--ev-shadow-lg);
        }
        .ev-hero::before { content:""; position:absolute; inset:0; pointer-events:none; background: radial-gradient(circle at 78% 40%, rgba(34,197,94,.10), transparent 28%), radial-gradient(circle at 10% 0%, rgba(56,189,248,.08), transparent 30%); }
        .ev-hero-copy { position: relative; z-index: 2; padding: 48px 44px; display:flex; flex-direction:column; justify-content:center; }
        .ev-hero-title { margin: 18px 0 14px; color:#fff; font-size: clamp(36px, 4vw, 58px); line-height:.98; letter-spacing:-.055em; font-weight:800; }
        .ev-hero-description { max-width: 620px; color:var(--ev-text-secondary); font-size:15px; line-height:1.7; }
        .ev-hero-media { position: relative; min-height: 350px; overflow:hidden; }
        .ev-hero-media::after { content:""; position:absolute; inset:0; background:linear-gradient(90deg, #07111F 0%, rgba(7,17,31,.42) 28%, rgba(7,17,31,.04) 75%), linear-gradient(180deg, rgba(7,17,31,0) 55%, rgba(7,17,31,.45) 100%); }
        .ev-hero-media img { width:100%; height:100%; min-height:350px; object-fit:cover; display:block; }
        .ev-hero-stat { position:absolute; z-index:3; right:24px; bottom:22px; display:flex; gap:10px; flex-wrap:wrap; justify-content:flex-end; }
        .ev-floating-stat { padding:10px 12px; border-radius:12px; background:rgba(15,29,47,.72); border:1px solid rgba(255,255,255,.08); backdrop-filter: blur(14px); box-shadow:var(--ev-shadow-sm); }
        .ev-floating-stat strong { display:block; color:#fff; font-size:15px; }
        .ev-floating-stat span { color:var(--ev-text-muted); font-size:10px; text-transform:uppercase; letter-spacing:.08em; }

        .ev-section-head { display:flex; align-items:flex-end; justify-content:space-between; gap:16px; margin: 28px 0 14px; }
        .ev-section-kicker { color:var(--ev-primary); font-size:11px; font-weight:800; letter-spacing:.12em; text-transform:uppercase; }
        .ev-section-title { margin:4px 0 0; color:var(--ev-text); font-size:20px; font-weight:750; letter-spacing:-.025em; }
        .ev-section-desc { margin:3px 0 0; color:var(--ev-text-muted); font-size:12px; }

        .ev-kpi-card { height:auto; min-height:160px; padding:28px 24px; border:1px solid rgba(255,255,255,0.05); border-radius:18px; background:linear-gradient(180deg, var(--ev-surface), rgba(16,29,47,0.7)); box-shadow:var(--ev-shadow-sm); transition:transform 200ms cubic-bezier(0.4, 0, 0.2, 1), box-shadow 200ms cubic-bezier(0.4, 0, 0.2, 1), border-color 200ms ease; display:flex; flex-direction:column; justify-content:space-between;}
        .ev-kpi-card:hover { transform:translateY(-3px); border-color:rgba(34,197,94,.40); box-shadow:var(--ev-shadow-glow); }
        .ev-kpi-top { display:flex; align-items:center; justify-content:space-between; gap:12px; }
        .ev-kpi-label { color:var(--ev-text-secondary); font-size:12px; font-weight:800; letter-spacing:.11em; text-transform:uppercase; line-height: 1.3;}
        .ev-icon-box { width:42px; height:42px; display:grid; place-items:center; border-radius:12px; background:linear-gradient(135deg, rgba(34,197,94,.15), rgba(34,197,94,.05)); border:1px solid rgba(34,197,94,.25); flex-shrink: 0; box-shadow: 0 4px 12px rgba(34,197,94,.1);}
        .ev-kpi-value { margin-top:20px; color:var(--ev-text); font-size:32px; line-height:1; font-weight:800; letter-spacing:-.035em; }
        .ev-kpi-sub { margin-top:12px; display:flex; align-items:center; gap:6px; color:var(--ev-text-muted); font-size:12px; }

        .ev-chart-head { display:flex; align-items:flex-start; gap:14px; padding:24px 24px 16px; margin-top: 16px; border:1px solid rgba(255,255,255,0.05); border-bottom:0; border-radius:20px 20px 0 0; background:linear-gradient(180deg, var(--ev-surface), rgba(16,29,47,0.7)); }
        .ev-chart-icon { flex:0 0 auto; width:40px; height:40px; display:grid; place-items:center; border-radius:12px; background:linear-gradient(135deg, rgba(56,189,248,.15), rgba(56,189,248,.05)); border:1px solid rgba(56,189,248,.25); box-shadow: 0 4px 12px rgba(56,189,248,.1); }
        .ev-chart-title { color:var(--ev-text); font-size:16px; font-weight:800; }
        .ev-chart-description { margin-top:4px; color:var(--ev-text-muted); font-size:12.5px; line-height:1.5; }
        .ev-chart-body { padding: 0 16px; border-left:1px solid rgba(255,255,255,0.05); border-right:1px solid rgba(255,255,255,0.05); background:rgba(16,29,47,0.7); }
        .ev-chart-foot { padding:16px 24px 20px; border:1px solid rgba(255,255,255,0.05); border-top:0; border-radius:0 0 20px 20px; background:rgba(16,29,47,0.7); }
        .ev-insight { display:flex; align-items:flex-start; gap:16px; padding:20px 24px; margin: 16px 0; min-height: 110px; border-radius:14px; background:rgba(20,34,56,.90); border:1px solid rgba(255,255,255,.08); border-left:4px solid var(--ev-primary); color:var(--ev-text-secondary); font-size:12.5px; line-height:1.6; box-shadow: 0 8px 24px rgba(0,0,0,0.15); }
        .ev-insight-label { display:block; margin-bottom:4px; color:var(--ev-text); font-size:10px; font-weight:800; text-transform:uppercase; letter-spacing:.1em; }

        .ev-reco { position:relative; overflow:hidden; padding:32px; border:1px solid rgba(34,197,94,.22); border-radius:20px; background:var(--ev-surface); box-shadow:var(--ev-shadow-md); margin: 8px 0 32px; }
        .ev-reco::after { content:""; position:absolute; width:240px; height:240px; right:-100px; top:-120px; border-radius:50%; background:rgba(34,197,94,.10); filter:blur(2px); }
        .ev-reco-grid { position:relative; z-index:2; display:grid; grid-template-columns:1fr auto; gap:24px; align-items:center; }
        .ev-reco-kicker { color:var(--ev-lime); font-size:11px; font-weight:800; letter-spacing:.12em; text-transform:uppercase; }
        .ev-reco-name { margin-top:8px; color:#fff; font-size:32px; font-weight:800; letter-spacing:-.035em; }
        .ev-reco-meta { margin-top:6px; color:var(--ev-text-muted); font-size:13px; }
        .ev-reco-score { text-align:right; }
        .ev-reco-score strong { display:block; color:var(--ev-lime); font-size:36px; font-weight:800; }
        .ev-reco-score span { color:var(--ev-text-muted); font-size:11px; text-transform:uppercase; letter-spacing:.1em; }

        .ev-badge { display:inline-flex; align-items:center; gap:6px; padding:6px 12px; border-radius:999px; border:1px solid var(--ev-border); background:rgba(255,255,255,.04); color:var(--ev-text-secondary); font-size:11px; font-weight:750; text-transform:uppercase; letter-spacing:.07em; }
        .ev-badge-green { color:var(--ev-lime); border-color:rgba(34,197,94,.24); background:rgba(34,197,94,.08); }
        .ev-badge-blue { color:#bfdbfe; border-color:rgba(56,189,248,.24); background:rgba(56,189,248,.08); }
        .ev-badge-violet { color:#ddd6fe; border-color:rgba(139,92,246,.24); background:rgba(139,92,246,.08); }
        .ev-badge-orange { color:#fde68a; border-color:rgba(245,158,11,.24); background:rgba(245,158,11,.08); }

        .ev-spec-grid { display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:20px; }
        .ev-spec { padding:24px; border:1px solid var(--ev-border); border-radius:16px; background:rgba(20,34,56,.75); display:flex; flex-direction:column; justify-content:center;}
        .ev-spec-label { color:var(--ev-text-muted); font-size:10px; text-transform:uppercase; letter-spacing:.09em; font-weight:800; margin-bottom: 8px;}
        .ev-spec-value { margin-top:4px; color:#fff; font-size:22px; font-weight:800; }

        .ev-vehicle-card { padding:20px; border:1px solid var(--ev-border); border-radius:18px; background:var(--ev-surface); }
        .ev-vehicle-title { margin-top:7px; color:#fff; font-size:22px; font-weight:800; letter-spacing:-.03em; }
        .ev-vehicle-price { margin-top:14px; color:#86efac; font-size:24px; font-weight:800; }

        /* ---------- DataFrame ---------- */
        [data-testid="stDataFrame"] { border:1px solid var(--ev-border) !important; border-radius:16px !important; overflow:hidden !important; }

        /* ---------- Mobile ---------- */
        @media (max-width: 1100px) {
            .block-container { padding: 24px 24px 40px !important; }
            .ev-hero { grid-template-columns:1fr; }
            .ev-hero-media { min-height:260px; }
            .ev-hero-media img { min-height:260px; }
            .ev-hero-copy { padding:34px 30px; }
            .ev-hero-title { font-size:42px; }
        }
        @media (max-width: 760px) {
            .block-container { padding:18px 14px 32px !important; }
            [data-testid="stHorizontalBlock"] { flex-wrap:wrap !important; }
            .ev-hero-copy { padding:28px 22px; }
            .ev-hero-title { font-size:34px; }
            .ev-hero-stat { position:static; padding:14px; justify-content:flex-start; }
            .ev-spec-grid { grid-template-columns:1fr 1fr; }
            .ev-reco-grid { grid-template-columns:1fr; }
            .ev-reco-score { text-align:left; }
            .ev-page-title { font-size:28px; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
