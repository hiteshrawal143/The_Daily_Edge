"""Design system CSS for Life Time Library – The Daily Edge (Navy, Ivory & Muted Gold)."""

from __future__ import annotations

import streamlit as st


def inject_theme_css() -> None:
    """Inject high-contrast editorial CSS using component-specific selectors."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

        :root {
            --ltl-navy: #0B162C;
            --ltl-navy-soft: #16294E;
            --ltl-ivory: #FAF8F3;
            --ltl-card: #FFFFFF;
            --ltl-border: #DDD5C5;
            --ltl-gold: #C59B38;
            --ltl-gold-hover: #D6AC47;
            --ltl-gold-soft: #FBF6E8;
            --ltl-text: #17243A;
            --ltl-muted: #536174;
            --ltl-health: #1F7A5C;
            --ltl-health-bg: #F2FAF6;
            --ltl-wealth: #1D4ED8;
            --ltl-wealth-bg: #F3F7FE;
            --ltl-wisdom: #6D28D9;
            --ltl-wisdom-bg: #F7F4FE;
            --ltl-linkedin: #0A66C2;
        }

        /* =========================================================
           1. MAIN CANVAS & BASE TYPOGRAPHY
           ========================================================= */
        .stApp {
            background-color: var(--ltl-ivory);
            color: var(--ltl-text);
            font-family: 'Inter', 'Segoe UI', system-ui, -apple-system, sans-serif;
        }

        .main .block-container {
            max-width: 1180px;
            padding-top: 2rem;
            padding-bottom: 1.5rem;
        }

        [data-testid="stMain"] h1,
        [data-testid="stMain"] h2,
        [data-testid="stMain"] h3,
        [data-testid="stMain"] h4 {
            color: var(--ltl-navy);
        }

        [data-testid="stMain"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stMain"] [data-testid="stMarkdownContainer"] li {
            color: var(--ltl-text);
        }

        [data-testid="stMain"] [data-testid="stCaptionContainer"] p {
            color: var(--ltl-muted) !important;
        }

        /* Keep hero, footer, and custom dark-surface text bright */
        .ltl-hero, .ltl-hero p, .ltl-hero div,
        .ltl-footer, .ltl-footer p, .ltl-footer div {
            color: inherit;
        }

        /* =========================================================
           2. HEADER & SIDEBAR OPEN / CLOSE CONTROLS
           ========================================================= */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        [data-testid="stAppDeployButton"],
        [data-testid="stToolbarActions"],
        .stAppDeployButton,
        .stDeployButton {
            display: none !important;
        }

        header[data-testid="stHeader"] {
            background: rgba(250, 248, 243, 0.92) !important;
            backdrop-filter: blur(6px);
            border-bottom: 1px solid rgba(221, 213, 197, 0.55);
        }

        /* Collapsed Sidebar Expand Button (visible on light ivory header) */
        [data-testid="stExpandSidebarButton"],
        [data-testid="collapsedControl"] button,
        header[data-testid="stHeader"] button[kind="headerNoPadding"] {
            background-color: var(--ltl-navy) !important;
            color: #FAF8F3 !important;
            border: 1px solid var(--ltl-gold) !important;
            border-radius: 8px !important;
            min-width: 36px !important;
            min-height: 36px !important;
            box-shadow: 0 2px 8px rgba(11, 22, 44, 0.16) !important;
        }
        [data-testid="stExpandSidebarButton"]:hover,
        [data-testid="collapsedControl"] button:hover,
        header[data-testid="stHeader"] button[kind="headerNoPadding"]:hover {
            background-color: var(--ltl-navy-soft) !important;
            border-color: var(--ltl-gold-hover) !important;
        }
        [data-testid="stExpandSidebarButton"] svg,
        [data-testid="stExpandSidebarButton"] [data-testid="stIconMaterial"],
        [data-testid="stExpandSidebarButton"] span,
        [data-testid="collapsedControl"] button svg,
        [data-testid="collapsedControl"] button [data-testid="stIconMaterial"],
        [data-testid="collapsedControl"] button span,
        header[data-testid="stHeader"] button svg,
        header[data-testid="stHeader"] button [data-testid="stIconMaterial"],
        header[data-testid="stHeader"] button span {
            color: #FAF8F3 !important;
            fill: #FAF8F3 !important;
            stroke: #FAF8F3 !important;
        }

        /* =========================================================
           3. DEEP NAVY SIDEBAR & NAVIGATION
           ========================================================= */
        section[data-testid="stSidebar"] {
            background-color: var(--ltl-navy) !important;
            border-right: 1px solid #1E2E4D;
        }

        section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] *,
        section[data-testid="stSidebar"] .stRadio label span,
        section[data-testid="stSidebar"] .stRadio label p {
            color: #E2E8F0 !important;
        }

        /* Sidebar Collapse Button inside dark sidebar */
        section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] button,
        section[data-testid="stSidebar"] button[kind="headerNoPadding"],
        section[data-testid="stSidebar"] button[data-testid="stBaseButton-headerNoPadding"] {
            background-color: rgba(255, 255, 255, 0.12) !important;
            color: #FAF8F3 !important;
            border: 1px solid rgba(197, 155, 56, 0.55) !important;
            border-radius: 8px !important;
            min-width: 34px !important;
            min-height: 34px !important;
        }
        section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] button:hover,
        section[data-testid="stSidebar"] button[kind="headerNoPadding"]:hover {
            background-color: rgba(197, 155, 56, 0.28) !important;
            border-color: var(--ltl-gold-hover) !important;
        }
        section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] svg,
        section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] [data-testid="stIconMaterial"],
        section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] span,
        section[data-testid="stSidebar"] button svg,
        section[data-testid="stSidebar"] button [data-testid="stIconMaterial"],
        section[data-testid="stSidebar"] button span {
            color: #FAF8F3 !important;
            fill: #FAF8F3 !important;
            stroke: #FAF8F3 !important;
        }

        /* Sidebar Navigation Items */
        section[data-testid="stSidebar"] .stRadio > div {
            gap: 0.2rem;
        }
        section[data-testid="stSidebar"] .stRadio label {
            border-radius: 10px;
            padding: 0.44rem 0.72rem;
            border-left: 3px solid transparent;
            transition: background-color 0.15s ease, border-color 0.15s ease;
        }
        section[data-testid="stSidebar"] .stRadio label:hover {
            background-color: var(--ltl-navy-soft) !important;
        }
        section[data-testid="stSidebar"] .stRadio label:has(input:checked),
        section[data-testid="stSidebar"] .stRadio label[data-selected="true"] {
            background-color: #1A325D !important;
            border-left: 3px solid var(--ltl-gold) !important;
        }
        section[data-testid="stSidebar"] .stRadio label:has(input:checked) p,
        section[data-testid="stSidebar"] .stRadio label[data-selected="true"] p {
            color: #F4DE9D !important;
            font-weight: 600 !important;
        }

        /* =========================================================
           4. BUTTONS (PRIMARY = MUTED GOLD, SECONDARY = DEEP NAVY)
           ========================================================= */
        [data-testid="stMain"] .stButton > button,
        [data-testid="stMain"] .stFormSubmitButton > button,
        [data-testid="stMain"] button[data-testid="stBaseButton-secondary"],
        [data-testid="stMain"] button[data-testid="stBaseButton-primary"],
        [data-testid="stMain"] button[data-testid="stBaseButton-secondaryFormSubmit"],
        [data-testid="stMain"] button[data-testid="stBaseButton-primaryFormSubmit"] {
            border-radius: 10px !important;
            min-height: 40px !important;
            padding: 0.45rem 1rem !important;
            font-weight: 600 !important;
            font-size: 0.87rem !important;
            line-height: 1.3 !important;
            transition: all 0.16s ease !important;
            cursor: pointer !important;
        }

        /* Secondary Action Buttons: High-contrast Deep Navy */
        [data-testid="stMain"] .stButton > button[kind="secondary"],
        [data-testid="stMain"] button[data-testid="stBaseButton-secondary"],
        [data-testid="stMain"] button[data-testid="stBaseButton-secondaryFormSubmit"] {
            background-color: #13264A !important;
            color: #FFFFFF !important;
            border: 1px solid #0B162C !important;
            box-shadow: 0 2px 6px rgba(11, 22, 44, 0.10) !important;
        }
        [data-testid="stMain"] .stButton > button[kind="secondary"] *,
        [data-testid="stMain"] button[data-testid="stBaseButton-secondary"] *,
        [data-testid="stMain"] button[data-testid="stBaseButton-secondaryFormSubmit"] * {
            color: #FFFFFF !important;
        }
        [data-testid="stMain"] .stButton > button[kind="secondary"]:hover,
        [data-testid="stMain"] button[data-testid="stBaseButton-secondary"]:hover,
        [data-testid="stMain"] button[data-testid="stBaseButton-secondaryFormSubmit"]:hover {
            background-color: #1E3A6E !important;
            border-color: var(--ltl-gold) !important;
            color: #FFFFFF !important;
        }

        /* Primary Action Buttons: Premium Muted Gold with Deep Navy Text */
        [data-testid="stMain"] .stButton > button[kind="primary"],
        [data-testid="stMain"] button[data-testid="stBaseButton-primary"],
        [data-testid="stMain"] button[data-testid="stBaseButton-primaryFormSubmit"] {
            background-color: var(--ltl-gold) !important;
            color: var(--ltl-navy) !important;
            border: 1px solid #9F7A22 !important;
            box-shadow: 0 2px 8px rgba(197, 155, 56, 0.25) !important;
        }
        [data-testid="stMain"] .stButton > button[kind="primary"] *,
        [data-testid="stMain"] button[data-testid="stBaseButton-primary"] *,
        [data-testid="stMain"] button[data-testid="stBaseButton-primaryFormSubmit"] * {
            color: var(--ltl-navy) !important;
        }
        [data-testid="stMain"] .stButton > button[kind="primary"]:hover,
        [data-testid="stMain"] button[data-testid="stBaseButton-primary"]:hover,
        [data-testid="stMain"] button[data-testid="stBaseButton-primaryFormSubmit"]:hover {
            background-color: var(--ltl-gold-hover) !important;
            border-color: var(--ltl-navy) !important;
        }

        /* Focus, Active & Disabled states */
        [data-testid="stMain"] .stButton > button:focus-visible,
        [data-testid="stMain"] .stFormSubmitButton > button:focus-visible {
            outline: 3px solid var(--ltl-gold) !important;
            outline-offset: 2px !important;
        }
        [data-testid="stMain"] .stButton > button:active,
        [data-testid="stMain"] .stFormSubmitButton > button:active {
            transform: translateY(1px);
        }
        [data-testid="stMain"] .stButton > button:disabled {
            opacity: 0.5 !important;
            cursor: not-allowed !important;
        }

        /* =========================================================
           5. INPUTS, SELECTBOXES, DROPDOWNS, RADIO & CHECKBOXES
           ========================================================= */
        [data-testid="stMain"] [data-testid="stWidgetLabel"] label,
        [data-testid="stMain"] [data-testid="stWidgetLabel"] p {
            color: var(--ltl-text) !important;
            font-weight: 600 !important;
        }

        [data-testid="stMain"] [data-testid="stTextInput"] input,
        [data-testid="stMain"] [data-testid="stNumberInput"] input,
        [data-testid="stMain"] [data-testid="stDateInput"] input,
        [data-testid="stMain"] [data-testid="stTextArea"] textarea {
            background-color: #FFFFFF !important;
            color: var(--ltl-text) !important;
            -webkit-text-fill-color: var(--ltl-text) !important;
            border: 1px solid #C8BFA9 !important;
            border-radius: 10px !important;
        }
        [data-testid="stMain"] input::placeholder,
        [data-testid="stMain"] textarea::placeholder {
            color: #64748B !important;
            -webkit-text-fill-color: #64748B !important;
            opacity: 1 !important;
        }

        /* Selectbox & Multiselect Closed Surface */
        [data-testid="stMain"] [data-baseweb="select"] > div {
            background-color: #FFFFFF !important;
            color: var(--ltl-text) !important;
            border: 1px solid #C8BFA9 !important;
            border-radius: 10px !important;
        }
        [data-testid="stMain"] [data-baseweb="select"] span,
        [data-testid="stMain"] [data-baseweb="select"] div,
        [data-testid="stMain"] [data-baseweb="select"] svg {
            color: var(--ltl-text) !important;
            fill: var(--ltl-text) !important;
        }

        /* BaseWeb Dropdown Menu Portal (renders outside .stApp) */
        div[data-baseweb="popover"],
        div[data-baseweb="popover"] > div,
        ul[data-baseweb="menu"],
        [role="listbox"] {
            background-color: #FFFFFF !important;
            color: #17243A !important;
            border: 1px solid #C8BFA9 !important;
            border-radius: 10px !important;
            box-shadow: 0 12px 28px rgba(11, 22, 44, 0.14) !important;
        }
        ul[data-baseweb="menu"] li,
        [role="listbox"] [role="option"],
        [role="listbox"] [role="option"] * {
            background-color: #FFFFFF !important;
            color: #17243A !important;
        }
        [role="listbox"] [role="option"]:hover,
        [role="listbox"] [role="option"][aria-selected="true"],
        [role="listbox"] [role="option"]:hover * {
            background-color: #FBF6E8 !important;
            color: #0B162C !important;
            font-weight: 600 !important;
        }

        /* Radio & Checkbox Options in Main Area (including Knowledge Quiz) */
        [data-testid="stMain"] .stRadio div[role="radiogroup"] {
            gap: 0.45rem;
        }
        [data-testid="stMain"] .stRadio label[data-baseweb="radio"],
        [data-testid="stMain"] .stRadio label[data-testid="stRadioOption"] {
            background-color: #FFFFFF !important;
            border: 1px solid var(--ltl-border) !important;
            border-radius: 10px !important;
            padding: 0.55rem 0.9rem !important;
            margin: 0 !important;
            transition: all 0.15s ease;
        }
        [data-testid="stMain"] .stRadio label[data-baseweb="radio"]:hover,
        [data-testid="stMain"] .stRadio label[data-testid="stRadioOption"]:hover {
            background-color: var(--ltl-gold-soft) !important;
            border-color: var(--ltl-gold) !important;
        }
        [data-testid="stMain"] .stRadio label[data-baseweb="radio"]:has(input:checked),
        [data-testid="stMain"] .stRadio label[data-testid="stRadioOption"][data-selected="true"] {
            background-color: #EEF2FF !important;
            border: 2px solid var(--ltl-navy) !important;
        }
        [data-testid="stMain"] .stRadio label[data-baseweb="radio"] p,
        [data-testid="stMain"] .stRadio label[data-baseweb="radio"] span,
        [data-testid="stMain"] .stRadio label[data-testid="stRadioOption"] p,
        [data-testid="stMain"] .stRadio label[data-testid="stRadioOption"] span,
        [data-testid="stMain"] .stCheckbox label p {
            color: var(--ltl-text) !important;
            font-weight: 500 !important;
        }
        [data-testid="stMain"] .stRadio label[data-baseweb="radio"]:has(input:checked) p,
        [data-testid="stMain"] .stRadio label[data-testid="stRadioOption"][data-selected="true"] p {
            color: var(--ltl-navy) !important;
            font-weight: 700 !important;
        }

        /* =========================================================
           6. METRICS, EXPANDERS, ALERTS & TABLES
           ========================================================= */
        [data-testid="stMain"] [data-testid="stMetric"] {
            background-color: #FFFFFF !important;
            border: 1px solid var(--ltl-border) !important;
            border-radius: 12px !important;
            padding: 16px 18px !important;
            box-shadow: 0 2px 10px rgba(11, 22, 44, 0.04) !important;
        }
        [data-testid="stMain"] [data-testid="stMetricLabel"] p,
        [data-testid="stMain"] [data-testid="stMetricLabel"] label {
            color: var(--ltl-muted) !important;
            font-weight: 600 !important;
        }
        [data-testid="stMain"] [data-testid="stMetricValue"] div {
            color: var(--ltl-navy) !important;
            font-family: 'Playfair Display', Georgia, serif !important;
        }

        [data-testid="stMain"] [data-testid="stExpander"] {
            background-color: #FFFFFF !important;
            border: 1px solid var(--ltl-border) !important;
            border-radius: 12px !important;
        }
        [data-testid="stMain"] [data-testid="stExpander"] summary,
        [data-testid="stMain"] [data-testid="stExpander"] summary p,
        [data-testid="stMain"] [data-testid="stExpander"] summary svg {
            color: var(--ltl-navy) !important;
            fill: var(--ltl-navy) !important;
            font-weight: 600 !important;
        }

        [data-testid="stMain"] [data-testid="stAlert"] p,
        [data-testid="stMain"] [data-testid="stAlert"] div {
            color: #17243A !important;
        }

        /* =========================================================
           7. EDITORIAL HERO, CARDS, QUIZ & FOOTER
           ========================================================= */
        .ltl-serif {
            font-family: 'Playfair Display', Georgia, serif;
            letter-spacing: -0.01em;
        }

        .ltl-hero {
            background: linear-gradient(135deg, #0B162C 0%, #142647 100%);
            color: #FAF8F3;
            border-radius: 16px;
            padding: 28px 32px;
            border-bottom: 3px solid var(--ltl-gold);
            box-shadow: 0 10px 28px rgba(11, 22, 44, 0.10);
            margin-bottom: 1.5rem;
        }
        .ltl-hero-eyebrow {
            font-size: 0.74rem;
            text-transform: uppercase;
            letter-spacing: 0.16em;
            color: var(--ltl-gold) !important;
            font-weight: 700;
            margin-bottom: 6px;
        }
        .ltl-hero-title {
            font-family: 'Playfair Display', Georgia, serif;
            font-size: 2rem;
            font-weight: 700;
            color: #FFFFFF !important;
            margin: 0 0 6px 0;
            line-height: 1.2;
        }
        .ltl-hero-sub {
            font-size: 0.98rem;
            color: #CBD5E1 !important;
            margin: 0;
            line-height: 1.5;
        }
        .ltl-date-pill {
            display: inline-block;
            margin-top: 14px;
            background: rgba(197, 155, 56, 0.16);
            border: 1px solid rgba(197, 155, 56, 0.5);
            color: #F4DE9D !important;
            font-size: 0.78rem;
            font-weight: 600;
            padding: 4px 12px;
            border-radius: 999px;
        }

        .ltl-card {
            background: var(--ltl-card);
            border: 1px solid var(--ltl-border);
            border-radius: 14px;
            padding: 20px 22px;
            box-shadow: 0 4px 16px rgba(11, 22, 44, 0.04);
            height: 100%;
        }
        .ltl-pillar-card {
            height: 270px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            margin-bottom: 10px;
            overflow: hidden;
        }
        .ltl-recent-card {
            height: 270px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            margin-bottom: 10px;
            overflow: hidden;
        }
        .ltl-pillar-health { border-top: 4px solid var(--ltl-health); }
        .ltl-pillar-wealth { border-top: 4px solid var(--ltl-wealth); }
        .ltl-pillar-wisdom { border-top: 4px solid var(--ltl-wisdom); }

        .ltl-badge {
            display: inline-block;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            padding: 3px 10px;
            border-radius: 999px;
            margin-bottom: 10px;
        }
        .ltl-badge-health { background: var(--ltl-health-bg); color: var(--ltl-health) !important; }
        .ltl-badge-wealth { background: var(--ltl-wealth-bg); color: var(--ltl-wealth) !important; }
        .ltl-badge-wisdom { background: var(--ltl-wisdom-bg); color: var(--ltl-wisdom) !important; }
        .ltl-badge-gold { background: var(--ltl-gold-soft); color: #7C5808 !important; }

        .ltl-card-title {
            font-family: 'Playfair Display', Georgia, serif;
            font-size: 1.15rem;
            font-weight: 700;
            color: var(--ltl-navy) !important;
            margin: 0 0 8px 0;
            line-height: 1.35;
        }
        .ltl-card-text {
            font-size: 0.92rem;
            color: var(--ltl-muted) !important;
            line-height: 1.55;
            margin: 0 0 12px 0;
        }
        .ltl-meta {
            font-size: 0.78rem;
            color: #475569 !important;
            font-weight: 600;
        }

        .ltl-spotlight {
            background: linear-gradient(120deg, #FFFFFF 0%, #FBF8EF 100%);
            border: 1px solid #E8DFC5;
            border-left: 5px solid var(--ltl-gold);
            border-radius: 14px;
            padding: 22px 26px;
            box-shadow: 0 6px 20px rgba(11, 22, 44, 0.05);
            margin: 1rem 0 1.4rem 0;
        }

        .ltl-stat {
            background: #FFFFFF;
            border: 1px solid var(--ltl-border);
            border-radius: 12px;
            padding: 16px 18px;
            box-shadow: 0 2px 10px rgba(11, 22, 44, 0.03);
        }
        .ltl-stat-label {
            font-size: 0.76rem;
            text-transform: uppercase;
            letter-spacing: 0.07em;
            color: var(--ltl-muted) !important;
            font-weight: 600;
        }
        .ltl-stat-val {
            font-family: 'Playfair Display', Georgia, serif;
            font-size: 1.7rem;
            font-weight: 700;
            color: var(--ltl-navy) !important;
            margin-top: 4px;
        }

        .ltl-lesson-shell {
            background: #FFFFFF;
            border: 1px solid var(--ltl-border);
            border-radius: 16px;
            padding: 26px 30px;
            box-shadow: 0 6px 22px rgba(11, 22, 44, 0.04);
            margin-bottom: 1.25rem;
        }
        .ltl-section-label {
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.09em;
            color: var(--ltl-navy) !important;
            font-weight: 700;
            margin-top: 14px;
            margin-bottom: 4px;
        }
        .ltl-section-body {
            font-size: 0.98rem;
            line-height: 1.72;
            color: #1E293B !important;
            margin-bottom: 8px;
        }
        .ltl-takeaway-box {
            background: var(--ltl-gold-soft);
            border-left: 4px solid var(--ltl-gold);
            border-radius: 8px;
            padding: 12px 16px;
            margin-top: 14px;
            font-weight: 500;
            color: var(--ltl-navy) !important;
        }

        .ltl-quiz-qcard {
            background: #FFFFFF;
            border: 1px solid var(--ltl-border);
            border-left: 4px solid var(--ltl-navy);
            border-radius: 12px;
            padding: 16px 20px;
            margin-bottom: 10px;
        }
        .ltl-quiz-feedback-ok {
            background: #ECFDF5;
            border-left: 4px solid #1F7A5C;
            border-radius: 8px;
            padding: 12px 16px;
            margin-bottom: 10px;
            color: #14532D !important;
        }
        .ltl-quiz-feedback-bad {
            background: #FEF2F2;
            border-left: 4px solid #DC2626;
            border-radius: 8px;
            padding: 12px 16px;
            margin-bottom: 10px;
            color: #7F1D1D !important;
        }

        /* Premium Signature Footer (preserved intact) */
        .ltl-footer {
            margin-top: 3rem;
            background: linear-gradient(180deg, #0B162C 0%, #071021 100%);
            color: #CBD5E1;
            border-radius: 16px;
            padding: 28px 32px;
            border-top: 2px solid var(--ltl-gold);
            box-shadow: 0 10px 26px rgba(11, 22, 44, 0.12);
            text-align: center;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        .ltl-footer-brand {
            font-family: 'Playfair Display', Georgia, serif;
            font-size: 1.2rem;
            font-weight: 700;
            color: #FFFFFF !important;
            letter-spacing: 0.02em;
        }
        .ltl-footer-sub {
            font-size: 0.88rem;
            color: var(--ltl-gold) !important;
            font-weight: 600;
            margin-top: 2px;
        }
        .ltl-footer-creator {
            font-size: 0.9rem;
            color: #E2E8F0 !important;
            margin-top: 8px;
        }
        .ltl-linkedin-cta {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: rgba(10, 102, 194, 0.16);
            border: 1px solid rgba(96, 165, 250, 0.45);
            color: #93C5FD !important;
            text-decoration: none !important;
            padding: 8px 18px;
            border-radius: 999px;
            font-size: 0.88rem;
            font-weight: 600;
            transition: all 0.18s ease;
        }
        .ltl-linkedin-cta:hover {
            background: var(--ltl-linkedin);
            border-color: var(--ltl-linkedin);
            color: #FFFFFF !important;
            transform: translateY(-1px);
        }
        .ltl-footer-copy {
            font-size: 0.78rem;
            color: #94A3B8 !important;
            margin-top: 16px;
        }
        .ltl-footer-closing {
            font-size: 0.8rem;
            color: #CBD5E1 !important;
            font-style: italic;
            margin-top: 4px;
        }

        /* Responsive adjustments for smaller windows */
        @media (max-width: 900px) {
            .ltl-pillar-card, .ltl-recent-card {
                height: auto;
                min-height: 200px;
            }
            .ltl-hero {
                padding: 20px 22px;
            }
            .ltl-hero-title {
                font-size: 1.55rem;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
