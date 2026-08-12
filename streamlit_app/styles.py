import streamlit as st

def apply_custom_styles():
    st.markdown("""
        <style>
        /* Import Professional Typography */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

        /* =========================================
           1. DESIGN TOKENS (CSS Variables)
           ========================================= */
        :root {
            /* Surfaces & Backgrounds */
            --ev-bg: #07111F;
            --ev-surface: #111827;
            --ev-surface-elevated: #1E293B;
            --ev-surface-hover: #162033;
            
            /* Borders */
            --ev-border: #334155;
            --ev-border-subtle: #1F2937;
            
            /* Text Colors */
            --ev-text: #F8FAFC;
            --ev-text-secondary: #CBD5E1;
            --ev-text-muted: #94A3B8;
            
            /* Brand & Semantic Colors */
            --ev-primary: #10B981;
            --ev-primary-hover: #059669;
            --ev-blue: #3B82F6;
            --ev-teal: #14B8A6;
            --ev-warning: #F59E0B;
            --ev-danger: #EF4444;
            --ev-purple: #8B5CF6;
            
            /* Border Radius */
            --ev-radius-sm: 4px;
            --ev-radius-md: 8px;
            --ev-radius-lg: 12px;
            --ev-radius-xl: 16px;
            --ev-radius-2xl: 24px;
            
            /* Shadows */
            --ev-shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
            --ev-shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
            --ev-shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
            --ev-shadow-glow: 0 10px 15px -3px rgba(16, 185, 129, 0.15);
            
            /* Spacing (Base 4px) */
            --ev-space-1: 0.25rem;
            --ev-space-2: 0.5rem;
            --ev-space-3: 0.75rem;
            --ev-space-4: 1rem;
            --ev-space-6: 1.5rem;
            --ev-space-8: 2rem;
            --ev-space-10: 2.5rem;
        }

        /* =========================================
           2. GLOBAL RESETS & BASE TYPOGRAPHY
           ========================================= */
        html, body, [class*="css"] {
            font-family: 'Inter', system-ui, -apple-system, sans-serif !important;
        }
        
        .stApp {
            background-color: var(--ev-bg);
            color: var(--ev-text);
        }

        #MainMenu, footer, header {
            visibility: hidden !important;
            display: none !important;
        }

        .block-container {
            padding: var(--ev-space-8) var(--ev-space-10) !important;
            max-width: 1600px !important;
        }

        /* Typography Hierarchy */
        h1, h2, h3, h4, h5, h6 {
            color: var(--ev-text) !important;
            font-family: 'Inter', sans-serif !important;
        }
        h1 { font-size: 2.75rem !important; font-weight: 800 !important; letter-spacing: -0.03em !important; margin-bottom: var(--ev-space-2) !important;}
        h2 { font-size: 1.75rem !important; font-weight: 700 !important; letter-spacing: -0.02em !important; margin-bottom: var(--ev-space-4) !important; padding-bottom: var(--ev-space-2) !important; border-bottom: 1px solid var(--ev-border-subtle); margin-top: var(--ev-space-8) !important;}
        h3 { font-size: 1.25rem !important; font-weight: 600 !important; margin-bottom: var(--ev-space-3) !important;}

        /* =========================================
           3. TAILWIND-STYLE UTILITY CLASSES
           ========================================= */
        .ev-flex { display: flex; }
        .ev-flex-col { display: flex; flex-direction: column; }
        .ev-items-center { align-items: center; }
        .ev-justify-between { justify-content: space-between; }
        .ev-gap-2 { gap: var(--ev-space-2); }
        .ev-gap-4 { gap: var(--ev-space-4); }

        .ev-text-primary { color: var(--ev-primary); }
        .ev-text-muted { color: var(--ev-text-muted); }
        .ev-text-sm { font-size: 0.875rem; }
        .ev-text-lg { font-size: 1.125rem; }
        .ev-font-bold { font-weight: 700; }
        .ev-font-semibold { font-weight: 600; }

        .ev-uppercase { text-transform: uppercase; letter-spacing: 0.05em; }

        /* =========================================
           4. COMPONENT CLASSES
           ========================================= */
        /* Sidebar Styling */
        [data-testid="stSidebar"] {
            border-right: 1px solid var(--ev-border-subtle) !important;
            background-color: #0B1220 !important; /* Slightly darker than surface */
        }
        [data-testid="stSidebar"] .block-container {
            padding: var(--ev-space-6) !important;
        }

        /* Hide Streamlit Radio Buttons (used for nav) */
        div[role="radiogroup"] > label > div:first-child {
            display: none !important;
        }
        
        /* Custom Navigation Items */
        div[role="radiogroup"] > label {
            padding: var(--ev-space-3) var(--ev-space-4) !important;
            border-radius: var(--ev-radius-md) !important;
            margin-bottom: var(--ev-space-2) !important;
            background-color: transparent !important;
            transition: all 0.2s ease !important;
            border: 1px solid transparent !important;
        }
        div[role="radiogroup"] > label:hover {
            background-color: var(--ev-surface-elevated) !important;
        }
        div[role="radiogroup"] p {
            font-size: 1rem !important;
            font-weight: 500 !important;
            color: var(--ev-text-muted) !important;
            font-family: 'Inter', sans-serif !important;
        }
        
        /* Active Navigation State */
        div[role="radiogroup"] label[data-checked="true"] {
            background-color: rgba(16, 185, 129, 0.12) !important;
            border-left: 3px solid var(--ev-primary) !important;
            border-radius: 0 var(--ev-radius-md) var(--ev-radius-md) 0 !important;
        }
        div[role="radiogroup"] label[data-checked="true"] p {
            color: var(--ev-primary) !important;
            font-weight: 600 !important;
        }

        /* Custom Tabs */
        button[data-baseweb="tab"] {
            font-size: 1rem !important;
            color: var(--ev-text-muted) !important;
            padding: var(--ev-space-4) var(--ev-space-6) !important;
            border-bottom: 2px solid transparent !important;
            background-color: transparent !important;
            font-weight: 600 !important;
            transition: all 0.2s ease;
        }
        button[data-baseweb="tab"][aria-selected="true"] {
            color: var(--ev-primary) !important;
            border-bottom: 2px solid var(--ev-primary) !important;
        }
        button[data-baseweb="tab"]:hover {
            color: var(--ev-text) !important;
        }

        /* Sliders */
        div[data-testid="stSlider"] div[data-baseweb="slider"] > div > div > div:first-child,
        div[data-testid="stSlider"] div[data-baseweb="slider"] > div > div > div:first-child > div {
            background-color: var(--ev-primary) !important;
        }

        /* Selectboxes & Inputs */
        div[data-baseweb="select"] > div {
            background-color: var(--ev-surface) !important;
            border-color: var(--ev-border-subtle) !important;
            border-radius: var(--ev-radius-md) !important;
            color: var(--ev-text) !important;
        }
        
        /* Buttons */
        button[kind="secondary"] {
            background-color: var(--ev-surface-elevated) !important;
            border: 1px solid var(--ev-border) !important;
            color: var(--ev-text) !important;
            font-weight: 600 !important;
            border-radius: var(--ev-radius-md) !important;
            transition: all 0.2s ease;
            padding: var(--ev-space-2) var(--ev-space-4) !important;
        }
        button[kind="secondary"]:hover {
            border-color: var(--ev-primary) !important;
            color: var(--ev-primary) !important;
            transform: translateY(-1px);
        }
        button[kind="primary"] {
            background-color: var(--ev-primary) !important;
            color: #ffffff !important;
            font-weight: 600 !important;
            border-radius: var(--ev-radius-md) !important;
            border: none !important;
            transition: all 0.2s ease;
        }
        button[kind="primary"]:hover {
            background-color: var(--ev-primary-hover) !important;
            transform: translateY(-1px);
            box-shadow: var(--ev-shadow-glow);
        }
        
        /* Dataframes */
        [data-testid="stDataFrame"] {
            border-radius: var(--ev-radius-lg);
            overflow: hidden;
            border: 1px solid var(--ev-border-subtle);
        }

        /* Expander */
        .streamlit-expanderHeader {
            background-color: var(--ev-surface) !important;
            border-radius: var(--ev-radius-md) !important;
            border: 1px solid var(--ev-border-subtle) !important;
        }
        
        /* Custom Scrollbar for dark theme */
        ::-webkit-scrollbar { width: 8px; height: 8px; }
        ::-webkit-scrollbar-track { background: var(--ev-bg); }
        ::-webkit-scrollbar-thumb { background: var(--ev-border); border-radius: 4px; }
        ::-webkit-scrollbar-thumb:hover { background: var(--ev-text-muted); }

        </style>
    """, unsafe_allow_html=True)
