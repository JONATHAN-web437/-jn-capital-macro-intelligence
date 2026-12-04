import streamlit as st

import streamlit as st


def apply_theme():
    st.markdown("""
    <style>

    /* =====================================
       JN CAPITAL - INSTITUTIONAL DARK THEME
    ===================================== */

    .stApp {
        background: #0b0e13;
        color: #e7eaf0;
    }

    h1, h2, h3 {
        color: #dce3ed;
    }

    /* =====================================
       SIDEBAR APPEARANCE
    ===================================== */

    [data-testid="stSidebar"] {
        background: #101722 !important;
        border-right: 1px solid #263346;
    }

    [data-testid="stSidebar"] > div {
        background: #101722 !important;
    }

    /* Sidebar headings */

    [data-testid="stSidebar"] h2 {
        color: #d4af65 !important;
        letter-spacing: 1.5px;
        font-weight: 750;
    }

    [data-testid="stSidebar"] p {
        color: #9baabd;
    }

    /* Navigation labels */

    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        color: #c5cfdd !important;
        font-size: 14px;
        padding: 5px 8px;
        border-radius: 7px;
        transition: all 0.2s ease;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
        background: #1c2939;
        color: #e5c47b !important;
    }

    /* Gold accent */

    [data-testid="stSidebar"] hr {
        border-color: #344153;
    }

    /* =====================================
       COLLAPSED SIDEBAR HOVER EXPERIMENT
       DESKTOP ONLY
    ===================================== */

    @media (min-width: 769px) {

        section[data-testid="stSidebar"][data-collapsed="true"] {
            position: fixed !important;
            left: 0 !important;
            top: 0 !important;
            height: 100vh !important;

            width: 3.5rem !important;
            min-width: 3.5rem !important;
            max-width: 3.5rem !important;

            overflow: visible !important;
            z-index: 10000 !important;

            background: #101722 !important;
            border-right: 1px solid #344153;

            transition: width 0.25s ease,
                        max-width 0.25s ease;
        }

        section[data-testid="stSidebar"][data-collapsed="true"]:hover {
            width: 18rem !important;
            min-width: 18rem !important;
            max-width: 18rem !important;

            box-shadow: 12px 0 35px rgba(0,0,0,0.55);
        }

        section[data-testid="stSidebar"][data-collapsed="true"]
        [data-testid="stSidebarContent"] {
            width: 18rem !important;
            min-width: 18rem !important;
            height: 100vh !important;
            overflow-y: auto !important;
            overflow-x: hidden !important;
        }
    }

    /* =====================================
       JN CAPITAL METRIC CARDS
    ===================================== */

    .jn-card {
        border: 1px solid #273243;
        border-radius: 12px;
        padding: 16px 18px;
        background: linear-gradient(135deg, #141b26, #0e131b);
        min-height: 115px;
        transition: border-color 0.2s ease;
    }

    .jn-card:hover {
        border-color: #b99450;
    }

    .jn-label {
        color: #9aa8ba;
        font-size: 13px;
        letter-spacing: 1px;
    }

    .jn-value {
        color: #e9eef5;
        font-size: 28px;
        font-weight: 650;
        padding-top: 8px;
    }

    .jn-sub {
        color: #75869a;
        font-size: 12px;
        padding-top: 4px;
    }

    </style>
    """, unsafe_allow_html=True)


def metric_card(col, label, value, sub):
    with col:
        st.markdown(
            f'<div class="jn-card">'
            f'<div class="jn-label">{label}</div>'
            f'<div class="jn-value">{value}</div>'
            f'<div class="jn-sub">{sub}</div>'
            f'</div>',
            unsafe_allow_html=True
        )