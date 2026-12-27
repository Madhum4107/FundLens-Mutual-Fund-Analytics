"""
FundLens — Mutual Fund Analytics
Educational analytics dashboard built with Streamlit, Pandas, Plotly and SQLite.
The bundled data is historical and is not investment advice.
"""
from pathlib import Path
import sqlite3
import pandas as pd
import plotly.express as px
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "data" / "db" / "bluestock_mf.db"
RAW_DIR = BASE_DIR / "data" / "raw"

st.set_page_config(
    page_title="FundLens | Mutual Fund Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
:root { color-scheme: dark; }
.stApp { background: #0b1020; color: #e8edf7; }
[data-testid="stSidebar"] { background: #111a2e; border-right: 1px solid #24324d; }
[data-testid="stMetric"] { background: #121d33; border: 1px solid #263653; padding: 16px; border-radius: 12px; }
[data-testid="stMetricValue"] { color: #f1f5f9; }
[data-testid="stMetricLabel"] { color: #a9b8cf; }
h1, h2, h3 { color: #f8fafc; }
div[data-testid="stTabs"] button[aria-selected="true"] { color: #fb7185; }
.small-note { color: #9fb0c9; font-size: 0.9rem; }
</style>
""", unsafe_allow_html=True)

def build_database_from_csv():
    """Build the SQLite database from the repository's bundled CSV datasets."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    required = {
        "funds": RAW_DIR / "01_fund_master.csv",
        "nav": RAW_DIR / "02_nav_history.csv",
        "aum": RAW_DIR / "03_aum_by_fund_house.csv",
        "performance": RAW_DIR / "07_scheme_performance.csv",
    }
    missing = [str(path.relative_to(BASE_DIR)) for path in required.values() if not path.exists()]
    if missing:
        raise FileNotFoundError("Required CSV dataset(s) missing: " + ", ".join(missing))

    funds = pd.read_csv(required["funds"], dtype={"amfi_code": str})
    nav = pd.read_csv(required["nav"], dtype={"amfi_code": str}).rename(columns={"date": "nav_date"})
    performance = pd.read_csv(required["performance"], dtype={"amfi_code": str})
    aum = pd.read_csv(required["aum"]).rename(columns={"date": "quarter_date"})

    # Investor-level transaction records are not bundled in this public deployment.
    transactions = pd.DataFrame(columns=[
        "transaction_date", "transaction_type", "amount_inr", "kyc_status", "amfi_code"
    ])
    performance["is_anomaly"] = False

    with sqlite3.connect(DB_PATH) as conn:
        funds.to_sql("dim_fund", conn, if_exists="replace", index=False)
        nav[["nav_date", "nav", "amfi_code"]].to_sql("fact_nav", conn, if_exists="replace", index=False)
        performance.to_sql("fact_performance", conn, if_exists="replace", index=False)
        transactions.to_sql("fact_transactions", conn, if_exists="replace", index=False)
        aum.to_sql("fact_aum", conn, if_exists="replace", index=False)


@st.cache_data(show_spinner="Loading the analytics database…")
def load_tables(db_path: str):
    path = Path(db_path)
    if not path.exists():
        raise FileNotFoundError(f"Database not found: {path}")
    with sqlite3.connect(path) as conn:
        funds = pd.read_sql_query("SELECT * FROM dim_fund", conn)
        nav = pd.read_sql_query("""
            SELECT n.nav_date, n.nav, n.amfi_code, f.scheme_name, f.fund_house,
                   f.category, f.sub_category, f.risk_category
            FROM fact_nav n
            LEFT JOIN dim_fund f ON f.amfi_code = n.amfi_code
            WHERE n.nav IS NOT NULL
            ORDER BY n.nav_date
        """, conn)
        perf = pd.read_sql_query("""
            SELECT f.scheme_name, f.fund_house, f.category, f.risk_category,
                   p.return_1yr_pct, p.return_3yr_pct, p.return_5yr_pct,
                   p.sharpe_ratio, p.expense_ratio_pct, p.is_anomaly
            FROM fact_performance p
            LEFT JOIN dim_fund f ON f.amfi_code = p.amfi_code
        """, conn)
        tx = pd.read_sql_query("""
            SELECT t.transaction_date, t.transaction_type, t.amount_inr,
                   t.kyc_status, t.amfi_code, f.scheme_name, f.category
            FROM fact_transactions t
            LEFT JOIN dim_fund f ON f.amfi_code = t.amfi_code
        """, conn)
        aum = pd.read_sql_query("SELECT * FROM fact_aum", conn)
    sip_path = RAW_DIR / "04_monthly_sip_inflows.csv"
    folio_path = RAW_DIR / "06_industry_folio_count.csv"
    category_path = RAW_DIR / "05_category_inflows.csv"
    sip = pd.read_csv(sip_path) if sip_path.exists() else pd.DataFrame()
    folios = pd.read_csv(folio_path) if folio_path.exists() else pd.DataFrame()
    category_flows = pd.read_csv(category_path) if category_path.exists() else pd.DataFrame()
    for frame, col in [(nav, "nav_date"), (tx, "transaction_date"), (aum, "quarter_date"),
                       (sip, "month"), (folios, "month"), (category_flows, "month")]:
        if not frame.empty and col in frame.columns:
            frame[col] = pd.to_datetime(frame[col], errors="coerce")
    nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")
    if "amount_inr" in tx.columns:
        tx["amount_inr"] = pd.to_numeric(tx["amount_inr"], errors="coerce")
    return funds, nav, perf, tx, aum, sip, folios, category_flows

try:
    if not DB_PATH.exists():
        build_database_from_csv()
    funds, nav, perf, tx, aum, sip, folios, category_flows = load_tables(str(DB_PATH))
except Exception as exc:
    st.error("FundLens could not load its bundled data.")
    st.exception(exc)
    st.stop()

st.title("📊 FundLens")
st.caption("Mutual Fund Intelligence | Performance • Industry Trends • Investor Activity")
st.markdown(
    '<p class="small-note">A portfolio analytics project using the historical datasets bundled with this repository. '
    'Figures reflect the dataset period, not live market prices.</p>',
    unsafe_allow_html=True,
)

# Sidebar filters
st.sidebar.title("Explore FundLens")
st.sidebar.caption("Portfolio adaptation by Madhumitha M")
st.sidebar.markdown(
    "[GitHub](https://github.com/Madhum4107) · "
    "[LinkedIn](https://www.linkedin.com/in/madhumitha4107/)"
)
categories = sorted(nav["category"].dropna().astype(str).unique().tolist())
chosen_categories = st.sidebar.multiselect("Fund category", categories, default=categories)
fund_options = sorted(nav.loc[nav["category"].isin(chosen_categories), "scheme_name"].dropna().unique().tolist())
if not fund_options:
    fund_options = sorted(nav["scheme_name"].dropna().unique().tolist())
selected_fund = st.sidebar.selectbox("Mutual fund scheme", fund_options)
date_min = nav["nav_date"].min().date()
date_max = nav["nav_date"].max().date()
date_range = st.sidebar.date_input("NAV date range", value=(date_min, date_max),
                                   min_value=date_min, max_value=date_max)
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = date_min, date_max

filtered_nav = nav[
    (nav["scheme_name"] == selected_fund)
    & (nav["nav_date"].dt.date >= start_date)
    & (nav["nav_date"].dt.date <= end_date)
].sort_values("nav_date")
latest_nav_date = nav["nav_date"].max()
latest_aum_date = aum["quarter_date"].max() if not aum.empty else None
latest_aum = aum[aum["quarter_date"] == latest_aum_date]["aum_crore"].sum() if latest_aum_date is not None else 0
latest_sip = sip.sort_values("month").iloc[-1] if not sip.empty else None
latest_folio = folios.sort_values("month").iloc[-1] if not folios.empty else None

tab_overview, tab_funds, tab_industry, tab_investors, tab_about, tab_method = st.tabs(
    ["Overview", "Fund Explorer", "Industry Trends", "Investor Activity", "About Me", "About & Methodology"]
)

with tab_overview:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Schemes covered", f"{funds['amfi_code'].nunique():,}")
    c2.metric("NAV observations", f"{len(nav):,}")
    c3.metric("Latest industry AUM", f"₹{latest_aum/100000:.2f}L Cr" if latest_aum else "N/A")
    c4.metric("Latest NAV date", latest_nav_date.strftime("%d %b %Y") if pd.notna(latest_nav_date) else "N/A")
    st.subheader("Selected fund snapshot")
    if not filtered_nav.empty:
        latest = filtered_nav.iloc[-1]
        previous = filtered_nav.iloc[-2] if len(filtered_nav) > 1 else None
        delta = (latest["nav"] / previous["nav"] - 1) * 100 if previous is not None and previous["nav"] else None
        a, b, c = st.columns(3)
        a.metric("Latest NAV", f"₹{latest['nav']:.4f}", f"{delta:+.2f}% vs previous observation" if delta is not None else None)
        b.metric("Fund house", str(latest.get("fund_house") or "Not available"))
        c.metric("Risk category", str(latest.get("risk_category") or "Not available"))
        fig = px.area(filtered_nav, x="nav_date", y="nav", title=f"NAV history — {selected_fund}")
        fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                          xaxis_title="", yaxis_title="NAV (₹)", margin=dict(l=10,r=10,t=50,b=10))
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No NAV observations for the selected fund and date range.")
    st.subheader("Industry pulse")
    x, y = st.columns(2)
    with x:
        if latest_sip is not None:
            st.metric("Latest monthly SIP inflow", f"₹{latest_sip['sip_inflow_crore']:,.0f} Cr",
                      str(latest_sip["month"].strftime("%b %Y")))
        else:
            st.info("SIP data is not available.")
    with y:
        if latest_folio is not None:
            st.metric("Latest industry folios", f"{latest_folio['total_folios_crore']:.2f} Cr",
                      str(latest_folio["month"].strftime("%b %Y")))
        else:
            st.info("Folio data is not available.")

with tab_funds:
    st.subheader("Fund performance comparison")
    p = perf.copy()
    p = p[p["category"].isin(chosen_categories)] if chosen_categories else p
    if not p.empty:
        metric = st.selectbox("Rank funds by", ["return_1yr_pct", "return_3yr_pct", "return_5yr_pct", "sharpe_ratio"],
                              format_func=lambda v: {"return_1yr_pct":"1-year return (%)",
                                                    "return_3yr_pct":"3-year return (%)",
                                                    "return_5yr_pct":"5-year return (%)",
                                                    "sharpe_ratio":"Sharpe ratio"}[v])
        ranked = p.sort_values(metric, ascending=False, na_position="last")
        st.dataframe(ranked[["scheme_name","fund_house","category","risk_category",metric,
                             "expense_ratio_pct","sharpe_ratio"]].rename(columns={
                                 "scheme_name":"Fund","fund_house":"Fund house","category":"Category",
                                 "risk_category":"Risk category","expense_ratio_pct":"Expense ratio (%)",
                                 "sharpe_ratio":"Sharpe ratio"
                             }), use_container_width=True, hide_index=True)
        top = ranked.dropna(subset=[metric]).head(10)
        if not top.empty:
            fig = px.bar(top.sort_values(metric), x=metric, y="scheme_name", color="category",
                         orientation="h", title="Top 10 schemes by selected metric")
            fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                              plot_bgcolor="rgba(0,0,0,0)", yaxis_title="", xaxis_title=metric)
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No performance records match the selected category.")

with tab_industry:
    st.subheader("Industry-level trends")
    left, right = st.columns(2)
    with left:
        if not sip.empty:
            fig = px.line(sip.sort_values("month"), x="month", y="sip_inflow_crore",
                          markers=True, title="Monthly SIP inflows")
            fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                              plot_bgcolor="rgba(0,0,0,0)", xaxis_title="", yaxis_title="₹ crore")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("SIP inflow dataset unavailable.")
    with right:
        if not aum.empty:
            latest = aum[aum["quarter_date"] == aum["quarter_date"].max()].sort_values("aum_crore", ascending=False).head(10)
            fig = px.bar(latest.sort_values("aum_crore"), x="aum_crore", y="fund_house",
                         orientation="h", title="Top fund houses by latest available AUM")
            fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                              plot_bgcolor="rgba(0,0,0,0)", xaxis_title="₹ crore", yaxis_title="")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("AUM dataset unavailable.")
    if not category_flows.empty:
        fig = px.bar(category_flows, x="month", y="net_inflow_crore", color="category",
                     title="Monthly net inflows by category", barmode="group")
        fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                          plot_bgcolor="rgba(0,0,0,0)", xaxis_title="", yaxis_title="₹ crore")
        st.plotly_chart(fig, use_container_width=True)
    if not folios.empty:
        fig = px.line(folios, x="month", y="total_folios_crore", markers=True,
                      title="Mutual fund industry folio growth")
        fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                          plot_bgcolor="rgba(0,0,0,0)", xaxis_title="", yaxis_title="Folios (crore)")
        st.plotly_chart(fig, use_container_width=True)

with tab_investors:
    st.subheader("Investor transaction analytics")
    if not tx.empty:
        t1, t2, t3 = st.columns(3)
        t1.metric("Transactions", f"{len(tx):,}")
        t2.metric("Transaction value", f"₹{tx['amount_inr'].sum()/10000000:,.2f} Cr")
        t3.metric("KYC verified share", f"{(tx['kyc_status'].astype(str).str.lower().eq('verified').mean()*100):.1f}%")
        tx_type = tx.groupby("transaction_type", as_index=False).agg(
            transaction_count=("amount_inr","size"), amount_inr=("amount_inr","sum"))
        left, right = st.columns(2)
        with left:
            fig = px.pie(tx_type, names="transaction_type", values="transaction_count",
                         hole=0.55, title="Transaction mix by count")
            fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)
        with right:
            fig = px.bar(tx_type, x="transaction_type", y="amount_inr",
                         title="Transaction value by type")
            fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                              plot_bgcolor="rgba(0,0,0,0)", xaxis_title="", yaxis_title="₹")
            st.plotly_chart(fig, use_container_width=True)
        tx_month = tx.dropna(subset=["transaction_date"]).assign(
            month=lambda d: d["transaction_date"].dt.to_period("M").astype(str)
        ).groupby(["month","transaction_type"], as_index=False)["amount_inr"].sum()
        fig = px.line(tx_month, x="month", y="amount_inr", color="transaction_type",
                      title="Monthly transaction value trend")
        fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                          plot_bgcolor="rgba(0,0,0,0)", xaxis_title="", yaxis_title="₹")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Transaction data is not available.")


with tab_about:
    st.subheader("About Me")
    profile_left, profile_right = st.columns([1, 2], gap="large")
    with profile_left:
        profile_photo = BASE_DIR / "assets" / "madhumitha-profile.png"
        if profile_photo.exists():
            st.image(str(profile_photo), caption="Madhumitha M", use_container_width=True)
        else:
            st.info("Profile photo is not available in this installation.")
    with profile_right:
        st.markdown("### Madhumitha M")
        st.markdown("**Data Analyst | AI & ML Enthusiast**")
        st.write(
            "I am a BE Computer Science and Engineering student specializing in "
            "Artificial Intelligence and Machine Learning. I am interested in "
            "Data Analytics, Data Science, and building practical, data-driven "
            "applications that turn information into useful insights."
        )
        st.markdown("**Areas of interest**")
        st.write("Data Analytics · Data Science · Python · SQL · Machine Learning · Data Visualization")
        st.markdown("**Contact & profiles**")
        st.markdown(
            "- Email: [madhum042007@gmail.com](mailto:madhum042007@gmail.com)\\n"
            "- LinkedIn: [linkedin.com/in/madhumitha4107](https://www.linkedin.com/in/madhumitha4107/)\\n"
            "- GitHub: [github.com/Madhum4107](https://github.com/Madhum4107)"
        )
    st.caption(
        "This page describes the portfolio maintainer. Original capstone project "
        "sources and third-party contributions are acknowledged in the attribution documentation."
    )

with tab_method:
    st.subheader("Project scope")
    st.write("FundLens explores mutual fund scheme performance, NAV history, industry-level AUM and SIP trends, and investor transaction patterns using the datasets bundled with this project.")
    st.markdown("**Technology:** Python · Pandas · SQLite · Plotly · Streamlit · Jupyter Notebook · SQL")
    st.markdown("**Data coverage**")
    st.write(f"- NAV history: {nav['nav_date'].min().date()} to {nav['nav_date'].max().date()} ({len(nav):,} records)")
    st.write(f"- Fund schemes: {funds['amfi_code'].nunique():,}")
    st.write(f"- Transactions: {len(tx):,}")
    st.write(f"- AUM observations: {len(aum):,}")
    st.warning("For educational and analytical demonstration only. Historical performance does not guarantee future results. This dashboard is not investment advice.")
    st.caption("Data sources and processing assumptions are documented in README.md and data_dictionary.md.")
