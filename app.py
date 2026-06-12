import streamlit as st
import requests
from bs4 import BeautifulSoup

# --- Live Data Fetching Functions ---

@st.cache_data(ttl=1800)  # Caches for 30 minutes to stay fast and avoid IP blocks
def fetch_live_gold_rates():
    """
    Fetches the live 24K, 22K, and 18K gold rates in Kolkata from Groww.
    Provides robust scraping with safe fallbacks if the page structure evolves.
    """
    try:
        url = "https://groww.in/gold-rates/gold-rate-today-in-kolkata"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        response = requests.get(url, headers=headers, timeout=8)
        if response.status_code != 200:
            return 153000, 140900, 114800
            
        soup = BeautifulSoup(response.text, 'html.parser')
        tables = soup.find_all('table')
        
        rate_24k = None
        rate_22k = None
        rate_18k = None
        
        # Parse 24K from Table 0
        if len(tables) > 0:
            rows = tables[0].find_all('tr')
            for row in rows:
                if '10 Gram' in row.text:
                    tds = row.find_all('td')
                    if len(tds) > 1:
                        val_str = tds[1].text
                        price_part = val_str.split('+')[0].split('-')[0]
                        clean = "".join(filter(str.isdigit, price_part.split('.')[0]))
                        rate_24k = int(clean)
                        
        # Parse 22K from Table 1
        if len(tables) > 1:
            rows = tables[1].find_all('tr')
            for row in rows:
                if '10 Gram' in row.text:
                    tds = row.find_all('td')
                    if len(tds) > 1:
                        val_str = tds[1].text
                        price_part = val_str.split('+')[0].split('-')[0]
                        clean = "".join(filter(str.isdigit, price_part.split('.')[0]))
                        rate_22k = int(clean)
                        
        # Parse 18K from Table 2
        if len(tables) > 2:
            rows = tables[2].find_all('tr')
            for row in rows:
                if '10 Gram' in row.text:
                    tds = row.find_all('td')
                    if len(tds) > 1:
                        val_str = tds[1].text
                        price_part = val_str.split('+')[0].split('-')[0]
                        clean = "".join(filter(str.isdigit, price_part.split('.')[0]))
                        rate_18k = int(clean)
                        
        return rate_24k or 153000, rate_22k or 140900, rate_18k or 114800
    except Exception:
        return 153000, 140900, 114800

@st.cache_data(ttl=1800)
def fetch_live_silver_rate():
    """
    Fetches the live silver rate per 10g in India from Groww.
    """
    try:
        url = "https://groww.in/silver-rates"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        response = requests.get(url, headers=headers, timeout=8)
        if response.status_code != 200:
            return 2466.0
            
        soup = BeautifulSoup(response.text, 'html.parser')
        tables = soup.find_all('table')
        
        if len(tables) > 0:
            rows = tables[0].find_all('tr')
            for row in rows:
                if '10 Gram' in row.text:
                    tds = row.find_all('td')
                    if len(tds) > 1:
                        val_str = tds[1].text
                        price_part = val_str.split('+')[0].split('-')[0]
                        clean = "".join(filter(lambda c: c.isdigit() or c == '.', price_part))
                        return float(clean)
    except Exception:
        pass
    return 2466.0  # Failsafe fallback

# --- UI Configuration & Premium Theme ---
st.set_page_config(
    page_title="Chandra Gini House | Valuation Terminal", 
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Inject Custom Premium Styles and Header (Luxury Light Theme)
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');

    /* Luxury Light Theme override */
    html, body, [data-testid="stAppViewContainer"], .stApp {
        font-family: 'Outfit', sans-serif !important;
        background-color: #f7f9fa !important; /* Soft platinum/cream white */
        color: #1e293b !important; /* Deep charcoal text */
    }
    
    /* Scrollbar customization */
    ::-webkit-scrollbar {
        width: 8px;
    }
    ::-webkit-scrollbar-track {
        background: #f7f9fa;
    }
    ::-webkit-scrollbar-thumb {
        background: #cbd5e1;
        border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: #bfa15f;
    }

    /* Premium Header Card - Light Mode */
    .header-container {
        padding: 30px;
        border-radius: 16px;
        background: linear-gradient(135deg, #ffffff 0%, #fcfaf2 100%);
        border: 1px solid rgba(191, 161, 95, 0.3);
        margin-bottom: 30px;
        box-shadow: 0 10px 30px rgba(191, 161, 95, 0.08);
        text-align: center;
    }

    .header-container h1 {
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
        letter-spacing: 1px;
        background: linear-gradient(90deg, #aa7c11 0%, #bfa15f 50%, #8c6206 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
        font-size: 2.3rem;
    }

    .header-container p {
        margin: 8px 0 0 0;
        color: #64748b;
        font-weight: 400;
        letter-spacing: 0.5px;
        font-size: 1.1rem;
    }

    /* Form inputs & containers styling */
    [data-testid="stVerticalBlock"] > div:has(div.stNumberInput),
    [data-testid="stVerticalBlock"] > div:has(div.stSlider),
    [data-testid="stVerticalBlock"] > div:has(div.stRadio) {
        background: #ffffff !important;
        border: 1px solid rgba(191, 161, 95, 0.2) !important;
        border-radius: 16px !important;
        padding: 24px !important;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.03) !important;
    }

    .stNumberInput input, .stTextInput input, .stSelectbox select {
        background-color: #ffffff !important;
        color: #0f172a !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 8px !important;
        font-family: 'Outfit', sans-serif !important;
        padding: 10px 14px !important;
    }

    .stNumberInput input:focus {
        border-color: #bfa15f !important;
        box-shadow: 0 0 0 3px rgba(191, 161, 95, 0.15) !important;
    }

    /* Custom Metric style cards */
    [data-testid="stMetricValue"] {
        font-size: 1.9rem !important;
        font-weight: 600 !important;
        color: #aa7c11 !important;
    }

    [data-testid="stMetricLabel"] {
        font-size: 0.85rem !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 1px;
        color: #64748b !important;
    }

    [data-testid="stMetric"] {
        background: #ffffff !important;
        border: 1px solid rgba(191, 161, 95, 0.2) !important;
        border-radius: 12px !important;
        padding: 16px 20px !important;
        box-shadow: 0 4px 20px rgba(191, 161, 95, 0.05) !important;
        transition: all 0.3s ease;
    }

    [data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        border-color: #bfa15f !important;
        box-shadow: 0 8px 24px rgba(191, 161, 95, 0.15) !important;
    }

    /* Section Subheaders style */
    h3 {
        color: #0f172a !important;
        font-weight: 600 !important;
        font-size: 1.4rem !important;
        border-left: 4px solid #bfa15f;
        padding-left: 12px;
        margin-bottom: 24px !important;
        margin-top: 10px !important;
    }

    /* Invoice Summary Card */
    .invoice-card {
        padding: 24px;
        border-radius: 16px;
        background: #ffffff;
        border: 1px solid rgba(191, 161, 95, 0.25);
        border-top: 5px solid #bfa15f;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.04);
        margin-top: 20px;
        box-sizing: border-box;
    }

    .invoice-card h4 {
        margin-top: 0;
        color: #0f172a;
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
        font-size: 1.25rem;
        letter-spacing: 0.5px;
        border-bottom: 2px solid #f1f5f9;
        padding-bottom: 12px;
    }

    .invoice-table {
        width: 100%;
        border-collapse: collapse;
    }

    .invoice-table tr {
        border-bottom: 1px solid #f1f5f9;
    }

    .invoice-table tr:last-child {
        border-bottom: none;
    }

    .invoice-table td {
        padding: 12px 10px; /* Added horizontal padding to prevent text overflow */
        font-size: 0.95rem; /* Sized appropriately to avoid running out of container */
        color: #475569;
        word-wrap: break-word;
    }

    .invoice-table td.amount {
        text-align: right;
        font-weight: 600;
        color: #0f172a;
    }

    .total-row {
        font-weight: 700;
        font-size: 1.25rem !important;
    }

    .total-row td {
        padding-top: 20px !important;
    }

    .total-row td.amount {
        color: #15803d !important; /* Luxury deep green for price */
    }

    div[data-testid="stHorizontalBlock"] {
        padding: 10px 0;
    }

    /* Input labels and titles styling */
    [data-testid="stWidgetLabel"] p, 
    label, 
    .stNumberInput label, 
    .stSlider label, 
    .stRadio label, 
    [data-testid="stWidgetLabel"] {
        color: #334155 !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
    }

    /* Tooltip and details visibility */
    [data-testid="stTooltipIcon"] {
        color: #bfa15f !important;
    }
    </style>
    
    <div class="header-container">
        <h1>🏢 CHANDRA GINI HOUSE</h1>
        <p>Jewelry Valuation & Asset Pricing Terminal</p>
    </div>
    """, 
    unsafe_allow_html=True
)

# Fetch current operational rates from live APIs
live_gold_24k, live_gold_22k, live_gold_18k = fetch_live_gold_rates()
live_silver_rate = fetch_live_silver_rate()

# --- Tabbed Navigation ---
tab_gold, tab_silver = st.tabs(["🥇 Gold Valuation", "🥈 Silver Valuation"])

# ==========================================
#               GOLD TAB
# ==========================================
with tab_gold:
    g_left, g_right = st.columns([1, 1.2], gap="large")

    with g_left:
        st.markdown("### 📊 Gold Parameters")
        
        # Live market rates reference display box
        st.markdown(
            f"""
            <div style="background-color: #fafcfb; padding: 14px; border-radius: 12px; border: 1px solid rgba(191, 161, 95, 0.25); border-left: 5px solid #bfa15f; margin-bottom: 20px; font-size: 0.95rem; box-shadow: 0 4px 15px rgba(191, 161, 95, 0.05);">
                <div style="font-weight: 700; color: #aa7c11; margin-bottom: 6px;">🪙 Live Kolkata Gold Rates (Today)</div>
                <div style="display: flex; justify-content: space-between; margin-bottom: 3px;">
                    <span style="color: #475569;">24K (Pure Gold):</span>
                    <strong style="color: #0f172a;">₹{live_gold_24k:,.2f}</strong>
                </div>
                <div style="display: flex; justify-content: space-between; margin-bottom: 3px;">
                    <span style="color: #475569;">22K (Jewelry Gold):</span>
                    <strong style="color: #0f172a;">₹{live_gold_22k:,.2f}</strong>
                </div>
                <div style="display: flex; justify-content: space-between;">
                    <span style="color: #475569;">18K (Standard Gold):</span>
                    <strong style="color: #0f172a;">₹{live_gold_18k:,.2f}</strong>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        gold_rate = st.number_input(
            "Chandra Gini Gold Rate (per 10g in ₹)", 
            min_value=1000, 
            max_value=500000, 
            value=live_gold_22k, # Defaults to live 22k rate
            step=500,
            key="g_rate"
        )
        
        g_purity_pct = st.slider(
            "Certified Purity (%)", 
            min_value=1, 
            max_value=100, 
            value=92, 
            key="g_pur",
            help="22K Gold translates to approximately 92% purity."
        )
        
        g_weight_unit = st.radio(
            "Select Weight Unit", 
            ["Grams (g)", "Milligrams (mg)"], 
            horizontal=True,
            help="Switch between Grams and Milligrams for convenience.",
            key="g_unit"
        )
        
        if g_weight_unit == "Grams (g)":
            g_weight_gms = st.number_input(
                "Precise Weight (Grams)", 
                min_value=0.001, 
                max_value=10000.0, 
                value=10.000, 
                step=0.001, 
                format="%.3f", 
                key="g_wt_g"
            )
        else:
            g_weight_mg = st.number_input(
                "Precise Weight (Milligrams)", 
                min_value=1.0, 
                max_value=10000000.0, 
                value=10000.0, 
                step=1.0, 
                format="%.1f", 
                key="g_wt_mg"
            )
            g_weight_gms = g_weight_mg / 1000.0
            
        g_making_charge_pct = st.slider("Chandra Gini Making Charge (%)", min_value=0, max_value=100, value=10, key="g_mc")
        g_gst_pct = st.number_input("Statutory GST (%)", min_value=0, max_value=30, value=3, step=1, key="g_gst")

    with g_right:
        st.markdown("### 💎 Gold Invoice Breakdown")
        try:
            one_gram_pure_rate = (gold_rate / 10) * (g_purity_pct / 100)
            g_base_value = one_gram_pure_rate * g_weight_gms
            g_making_amount = g_base_value * (g_making_charge_pct / 100)
            g_subtotal = g_base_value + g_making_amount
            g_gst_amount = g_subtotal * (g_gst_pct / 100)
            g_final_total = g_subtotal + g_gst_amount
            
            m_col1, m_col2 = st.columns(2)
            with m_col1:
                st.metric(label="Pure Price (per Gram)", value=f"₹{one_gram_pure_rate:,.2f}")
                st.metric(label="Total Base Gold Value", value=f"₹{g_base_value:,.2f}")
                st.metric(label="Calculated Weight", value=f"{g_weight_gms:,.3f} g")
            with m_col2:
                st.metric(label="Total Making Charges", value=f"₹{g_making_amount:,.2f}")
                st.metric(label="Statutory Tax (GST)", value=f"₹{g_gst_amount:,.2f}")
                st.metric(label="Equivalent Weight", value=f"{g_weight_gms * 1000:,.1f} mg")
                
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown(
                f"""
                <div class="invoice-card">
                    <h4>Official Gold Valuation Invoice</h4>
                    <table class="invoice-table">
                        <tr>
                            <td>Operational Unit Selected</td>
                            <td class="amount">{g_weight_unit}</td>
                        </tr>
                        <tr>
                            <td>Verified Weight</td>
                            <td class="amount">{g_weight_gms:,.3f} g ({g_weight_gms * 1000:,.1f} mg)</td>
                        </tr>
                        <tr>
                            <td>Item Subtotal (Metal + Crafting)</td>
                            <td class="amount">₹{g_subtotal:,.2f}</td>
                        </tr>
                        <tr>
                            <td>Integrated GST ({g_gst_pct}%)</td>
                            <td class="amount">₹{g_gst_amount:,.2f}</td>
                        </tr>
                        <tr class="total-row">
                            <td>Total Final Price</td>
                            <td class="amount">₹{g_final_total:,.2f}</td>
                        </tr>
                    </table>
                </div>
                """, unsafe_allow_html=True
            )
        except Exception:
            st.error("System calculation error. Please review your parameter constraints.")


# ==========================================
#               SILVER TAB
# ==========================================
with tab_silver:
    s_left, s_right = st.columns([1, 1.2], gap="large")

    with s_left:
        st.markdown("### 📊 Silver Parameters")
        
        # Live market rates reference display box for Silver
        st.markdown(
            f"""
            <div style="background-color: #fafcfb; padding: 14px; border-radius: 12px; border: 1px solid rgba(191, 161, 95, 0.25); border-left: 5px solid #bfa15f; margin-bottom: 20px; font-size: 0.95rem; box-shadow: 0 4px 15px rgba(191, 161, 95, 0.05);">
                <div style="font-weight: 700; color: #aa7c11; margin-bottom: 6px;">🪙 Live Kolkata Silver Rates (Today)</div>
                <div style="display: flex; justify-content: space-between; margin-bottom: 4px;">
                    <span style="color: #475569;">Silver Rate (per 10g):</span>
                    <strong style="color: #0f172a;">₹{live_silver_rate:,.2f}</strong>
                </div>
                <div style="display: flex; justify-content: space-between;">
                    <span style="color: #475569;">Silver Rate (per 1 kg):</span>
                    <strong style="color: #0f172a;">₹{live_silver_rate * 100:,.2f}</strong>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        silver_rate_10g = st.number_input(
            "Live Silver Rate (per 10g in ₹)", 
            min_value=100.0, 
            value=live_silver_rate, 
            step=50.0, 
            key="s_rate",
            help=f"Equivalent to ₹{live_silver_rate * 100:,.2f} per Kilogram."
        )
        
        s_weight_unit = st.radio(
            "Select Weight Unit (Silver)", 
            ["Grams (g)", "Milligrams (mg)"], 
            horizontal=True,
            help="Switch between Grams and Milligrams for convenience.",
            key="s_unit"
        )
        
        if s_weight_unit == "Grams (g)":
            s_weight_gms = st.number_input(
                "Precise Weight (Grams)", 
                min_value=0.001, 
                max_value=10000.0, 
                value=10.000, 
                step=0.001, 
                format="%.3f", 
                key="s_wt_g"
            )
        else:
            s_weight_mg = st.number_input(
                "Precise Weight (Milligrams)", 
                min_value=1.0, 
                max_value=10000000.0, 
                value=10000.0, 
                step=1.0, 
                format="%.1f", 
                key="s_wt_mg"
            )
            s_weight_gms = s_weight_mg / 1000.0
            
        s_purity_wastage = st.number_input("Purity + Wastage Factor (%)", min_value=1.0, max_value=200.0, value=112.0, key="s_pw")
        s_making_per_gram = st.number_input("Making Charge (₹ per gram)", min_value=0.0, value=150.0, step=10.0, key="s_mc")
        s_gst_pct = st.number_input("Statutory GST (%)", min_value=0, max_value=30, value=3, step=1, key="s_gst")

    with s_right:
        st.markdown("### 💎 Silver Invoice Breakdown")
        try:
            per_gram_base_rate = silver_rate_10g / 10
            s_adjusted_value = per_gram_base_rate * s_weight_gms * (s_purity_wastage / 100)
            s_making_total = s_making_per_gram * s_weight_gms
            s_subtotal = s_adjusted_value + s_making_total
            s_gst_amount = s_subtotal * (s_gst_pct / 100)
            s_final_total = s_subtotal + s_gst_amount
            
            m_col1, m_col2 = st.columns(2)
            with m_col1:
                st.metric(label="Adjusted Metal Value", value=f"₹{s_adjusted_value:,.2f}")
                st.metric(label="Total Making Charges", value=f"₹{s_making_total:,.2f}")
                st.metric(label="Calculated Weight", value=f"{s_weight_gms:,.3f} g")
            with m_col2:
                st.metric(label="Item Subtotal", value=f"₹{s_subtotal:,.2f}")
                st.metric(label=f"Statutory Tax ({s_gst_pct}% GST)", value=f"₹{s_gst_amount:,.2f}")
                st.metric(label="Equivalent Weight", value=f"{s_weight_gms * 1000:,.1f} mg")
                
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown(
                f"""
                <div class="invoice-card">
                    <h4>Official Silver Valuation Invoice</h4>
                    <table class="invoice-table">
                        <tr>
                            <td>Operational Unit Selected</td>
                            <td class="amount">{s_weight_unit}</td>
                        </tr>
                        <tr>
                            <td>Verified Weight</td>
                            <td class="amount">{s_weight_gms:,.3f} g ({s_weight_gms * 1000:,.1f} mg)</td>
                        </tr>
                        <tr>
                            <td>Adjusted Metal Value</td>
                            <td class="amount">₹{s_adjusted_value:,.2f}</td>
                        </tr>
                        <tr>
                            <td>Total Making Charges</td>
                            <td class="amount">₹{s_making_total:,.2f}</td>
                        </tr>
                        <tr>
                            <td>Item Subtotal (Metal + Crafting)</td>
                            <td class="amount">₹{s_subtotal:,.2f}</td>
                        </tr>
                        <tr>
                            <td>Integrated GST ({s_gst_pct}%)</td>
                            <td class="amount">₹{s_gst_amount:,.2f}</td>
                        </tr>
                        <tr class="total-row">
                            <td>Total Final Price</td>
                            <td class="amount">₹{s_final_total:,.2f}</td>
                        </tr>
                    </table>
                </div>
                """, unsafe_allow_html=True
            )
        except Exception:
            st.error("System calculation error. Please review your parameter constraints.")