import streamlit as st
import pandas as pd
import requests

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Energy Analyse Engine", 
    page_icon="⚡", 
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght=300;400;500;600;700&display=swap');
    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Inter', sans-serif;
        background-color: #f8fafc;
    }
    [data-testid="stSidebar"] {
        background-color: #0f172a !important;
    }
    [data-testid="stSidebar"] h2, [data-testid="stSidebar"] p, [data-testid="stSidebar"] li {
        color: #f8fafc !important;
    }
    .saas-card {
        background: #ffffff;
        padding: 24px;
        border-radius: 12px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        border: 1px solid #e2e8f0;
        margin-bottom: 20px;
    }
    .kpi-title {
        font-size: 12px;
        font-weight: 600;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    .kpi-value {
        font-size: 26px;
        font-weight: 700;
        color: #0f172a;
        margin-top: 4px;
    }
    </style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("<div style='padding-top: 20px;'></div>", unsafe_allow_html=True)
    st.markdown("<h2>EcoCode Analyser</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color:#94a3b8;'>Co<sub>2</sub> Computing Engine</p>", unsafe_allow_html=True)
    st.markdown("<hr style='border-color: #334155;'/>", unsafe_allow_html=True)
    st.markdown("<p style='font-weight:600; color:#cbd5e1;'>System Specifications</p>", unsafe_allow_html=True)
    st.markdown("""
    * **Engine Version:** v1.0.0 (API Connected)
    * **Telemetry:** Decoupled Architecture
    * **Carbon Grid Baseline:** Southern India Grid
    """, unsafe_allow_html=True)
    st.markdown("<hr style='border-color: #334155;'/>", unsafe_allow_html=True)
    st.caption("Designed & Developed by RAMESH A. | MSc IT")

st.markdown("<h1 style='font-size: 30px; font-weight: 700; color: #0f172a;'>ENERGY AWARE CODE ANALYSER</h1>", unsafe_allow_html=True)
st.markdown("<p style='font-size: 15px; color: #64748b; margin-bottom: 30px;'>An independent telemetry platform executing algorithmic analysis against hardware power baselines.</p>", unsafe_allow_html=True)

if "analysis_results" not in st.session_state:
    st.session_state.analysis_results = None

tab1, tab2, tab3 = st.tabs(["⚡ Profiler Workspace", "📊 Analytics & DB Logs", "📝 Custom Architecture Details"])

with tab1:
    col1, col2 = st.columns([11, 9], gap="large")
    with col1:
        st.markdown("<p style='font-weight:600; color:#334155;'>Enter your code!</p>", unsafe_allow_html=True)
        default_code = """# Input test script logic
total = 0
for i in range(4000000):
    total += i
print("Execution calculation finished. Output value:", total)"""
        user_code = st.text_area("Editor", value=default_code, height=350, label_visibility="collapsed")
        run_btn = st.button("ANALYSE VIA BACKEND", type="primary", use_container_width=True)

    with col2:
        st.markdown("<p style='font-weight:600; color:#334155;'>RESULT</p>", unsafe_allow_html=True)
        if run_btn:
            with st.spinner("Executing calculations via backend API server..."):
                try:
                    response = requests.post(f"{BACKEND_URL}/api/analyze", json={"code": user_code})
                    st.session_state.analysis_results = response.json()
                except Exception as e:
                    st.error(f"Backend Server Connection Refused: {e}")
                
        if st.session_state.analysis_results:
            res = st.session_state.analysis_results
            if res.get("error"):
                st.error(f"Compilation Error: {res['error']}")
            else:
                emissions = res["carbon_emissions_g"]
                status, bg, txt = ("OPTIMAL PROFILE (A+)", "#e6f4ea", "#137333") if emissions <= 0.0005 else ("HEAVY CARBON FOOTPRINT (F)", "#fce8e6", "#c5221f")
                st.markdown(f"<div style='background-color: {bg}; padding: 14px; border-radius: 8px; border: 1px solid {txt}33; text-align: center; margin-bottom: 20px;'><h3 style='color: {txt}; margin: 0; font-size: 18px; font-weight:700;'>{status}</h3></div>", unsafe_allow_html=True)
                
                k_col1, k_col2 = st.columns(2)
                with k_col1:
                    st.markdown(f"<div class='saas-card'><div class='kpi-title'>Runtime Duration</div><div class='kpi-value'>{res['execution_time']} <span style='font-size:14px; color:#64748b;'>sec</span></div></div>", unsafe_allow_html=True)
                    st.markdown(f"<div class='saas-card'><div class='kpi-title'>Peak Thread CPU</div><div class='kpi-value'>{res['cpu_usage']} <span style='font-size:14px; color:#64748b;'>%</span></div></div>", unsafe_allow_html=True)
                with k_col2:
                    st.markdown(f"<div class='saas-card'><div class='kpi-title'>Memory Commitment</div><div class='kpi-value'>{res['ram_usage']} <span style='font-size:14px; color:#64748b;'>MB</span></div></div>", unsafe_allow_html=True)
                    st.markdown(f"<div class='saas-card'><div class='kpi-title'>Calculated Carbon Footprint</div><div class='kpi-value'>{res['carbon_emissions_g']} <span style='font-size:14px; color:#64748b;'>g CO₂e</span></div></div>", unsafe_allow_html=True)
                with st.expander("🔍 Terminal Console Output"):
                    st.code(res["output"] if res["output"] else "[No active console streams]")
        else:
            st.info("Awaiting execution trigger.")

with tab2:
    st.markdown("<p style='font-size:16px; font-weight:600;'>Mathematical Execution Model Charts</p>", unsafe_allow_html=True)
    if st.session_state.analysis_results and not st.session_state.analysis_results.get("error"):
        res = st.session_state.analysis_results
        chart_df = pd.DataFrame({"State": ["System Idle", "Active Calculation Loop"], "CPU Utilization %": [4.0, float(res["cpu_usage"])], "Memory Footprint MB": [0.5, float(res["ram_usage"])]}).set_index("State")
        g1, g2 = st.columns(2)
        with g1:
            st.markdown("<div class='saas-card'><strong>CPU Load Scaling</strong>", unsafe_allow_html=True)
            st.bar_chart(chart_df["CPU Utilization %"], color="#0284c7")
            st.markdown("</div>", unsafe_allow_html=True)
        with g2:
            st.markdown("<div class='saas-card'><strong>RAM Delta Allocation</strong>", unsafe_allow_html=True)
            st.bar_chart(chart_df["Memory Footprint MB"], color="#10b981")
            st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.warning("Please execute a script inside the profiler workspace first.")

    st.markdown("<hr style='border-color: #cbd5e1;'/>", unsafe_allow_html=True)
    st.markdown("### 🗄️ Relational Database Audit Logs (Live Storage Table)")
    
    history_data = []
    try:
        history_response = requests.get(f"{BACKEND_URL}/api/history")
        history_data = history_response.json()
    except Exception:
        pass

    if history_data:
        st.dataframe(pd.DataFrame(history_data), use_container_width=True)
    else:
        st.info("Database cleanly initialized. Perform runs to write relational rows.")
        
   # --- FIXED & FORCE-REFRESHED CLEAR ALL LOG HISTORY ---
    st.markdown("<div style='margin-top: 10px;'></div>", unsafe_allow_html=True)
    if st.button("🗑️ CLEAR ALL LOG HISTORY", type="secondary"):
        with st.spinner("Purging database records..."):
            try:
                # 1. Fire the delete call to the FastAPI backend
                clear_req = requests.delete(f"{BACKEND_URL}/api/clear")
                
                if clear_req.status_code == 200:
                    # 2. Clear out Streamlit's temporary visual cache memory
                    st.session_state.analysis_results = None
                    if "df_history" in locals():
                        del df_history
                    
                    st.success("Database logs wiped cleanly!")
                    
                    # 3. Force Streamlit to instantly re-execute the app from line 1
                    st.rerun()
                else:
                    st.error(f"Backend refused clear request. Status: {clear_req.status_code}")
            except Exception as err:
                st.error(f"Cannot connect to backend to delete: {err}")

    st.markdown("<div class='saas-card'><strong>Custom Energy Mathematical Integration Pipeline</strong>", unsafe_allow_html=True)
    st.latex(r"\text{Power (W)} = \left(\frac{\text{CPU}\%}{100} \times \text{TDP}_{\text{processor}}\right) + \left(\text{RAM}_{\text{GB}} \times 0.375\text{W}\right)")
    st.latex(r"\text{Total Emissions (g CO}_2\text{e)} = \left(\frac{\text{Power (W)}}{1000}\right) \times \text{Time (Hours)} \times 708.0")
    st.markdown("</div>", unsafe_allow_html=True)

with tab3:
    st.markdown("<div class='saas-card'><h3 style='margin-top:0; color:#0f172a; font-size:20px; font-weight:600;'>System Architecture & Compliance Audit</h3>", unsafe_allow_html=True)
    info_col1, info_col2 = st.columns(2, gap="large")
    with info_col1:
        st.markdown("<div style='background-color:#f8fafc; padding:16px; border-radius:8px; border:1px solid #e2e8f0;'><h4>🔌 Telemetry Integration Layer</h4><p>The system implements hooks via <strong>psutil</strong> for process tracking.</p></div>", unsafe_allow_html=True)
    with info_col2:
        st.markdown("<div style='background-color:#f8fafc; padding:16px; border-radius:8px; border:1px solid #e2e8f0;'><h4>🌍 Environmental Mapping Layer</h4><p>Carbon emission constants use grid factors ($708.0\,g\,CO_2e$).</p></div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)