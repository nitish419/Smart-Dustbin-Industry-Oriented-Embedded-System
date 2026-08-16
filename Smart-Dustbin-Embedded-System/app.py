import streamlit as st
import plotly.graph_objects as go

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Live Smart Dustbin Monitor",
    page_icon="♻️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- HIGH CONTRAST CSS STYLING ---
st.markdown("""
    <style>
    .stApp { background-color: #F4FBF4; }
    h1, h2, h3, h4, h5, h6 { color: #0D3B0E !important; font-weight: 700 !important; }
    .main-title { font-size: 2.3rem; font-weight: 900; color: #0D3B0E; margin-bottom: 0px; }
    .sub-title { font-size: 1.1rem; color: #2E7D32; font-weight: 700; margin-bottom: 15px; }
    .metric-card { 
        background-color: white; padding: 18px; border-radius: 10px; 
        box-shadow: 0 4px 6px rgba(0,0,0,0.05); text-align: center;
        border-left: 5px solid #2E7D32;
    }
    </style>
""", unsafe_allow_html=True)

# --- SIDEBAR NAVIGATION & LIVE SIMULATION CONTROLLER ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3299/3299935.png", width=60)
    st.markdown("### **RELEARN IOT**")
    st.markdown("---")
    menu = st.radio("Navigation", ["Live Monitor 🖥️", "Analytics", "Settings"])
    st.markdown("---")
    
    st.markdown("### 🎛️ Simulation Override")
    # This slider lets you simulate live bin fill changes dynamically in your UI
    simulated_fill = st.slider("Test Bin Fill Level (%)", 0, 100, 93)
    
    st.markdown("---")
    st.info("System Status: **Online 🟢**\nHardware: **Active Simulation**")
    st.button("Log out", type="primary", use_container_width=True)

# ==========================================
# LIVE MONITOR PAGE
# ==========================================
if menu == "Live Monitor 🖥️":
    
    st.markdown('<p class="main-title">♻️ LIVE SMART DUSTBIN MONITOR</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">Real-Time Hardware Telemetry & Dashboard Interface</p>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    # Use the slider value as our live telemetry data stream
    current_fill = simulated_fill
    current_dist = max(2, int(20 - (current_fill * 0.18)))  # Calculates mock distance based on fill level
    
    bin_status_text = "Normal" if current_fill < 90 else "Full Alert ⚠️"
    status_color = "#2E7D32" if current_fill < 90 else "#D32F2F"

    col_sim, col_gauge = st.columns([2, 1])

    with col_sim:
        st.markdown("#### 🖥️ Sensor Telemetry Panel")
        st.info(f"💡 **Live Feed Active:** Drag the sidebar slider to test threshold changes and visual alerts.")
        
        st.markdown("<br>", unsafe_allow_html=True)

        m1, m2 = st.columns(2)
        
        with m1:
            st.markdown(f"""
                <div class="metric-card">
                    <p style="margin:0; font-size: 0.85rem; color: #555; font-weight: 600;">Ultrasonic Distance</p>
                    <h3 style="margin:5px 0 0 0; color: #0D3B0E; font-size: 1.8rem;">{current_dist} cm</h3>
                </div>
            """, unsafe_allow_html=True)
            
        with m2:
            st.markdown(f"""
                <div class="metric-card" style="border-left-color: {status_color};">
                    <p style="margin:0; font-size: 0.85rem; color: #555; font-weight: 600;">Current Bin Level</p>
                    <h3 style="margin:5px 0 0 0; color: {status_color}; font-size: 1.8rem;">
                        {current_fill}% <span style="font-size:0.75rem; font-weight:normal;">({bin_status_text})</span>
                    </h3>
                </div>
            """, unsafe_allow_html=True)

    with col_gauge:
        st.markdown("#### ⚡ Live Fill Gauge")
        
        fig_donut = go.Figure(data=[go.Pie(
            labels=['Filled', 'Empty'], 
            values=[current_fill, max(0, 100 - current_fill)], 
            hole=.75,
            marker_colors=[status_color, '#C8E6C9'],
            textinfo='none'
        )])
        fig_donut.update_layout(
            annotations=[dict(
                text=f'{current_fill}%', 
                x=0.5, y=0.5, 
                font_size=30, 
                showarrow=False, 
                font_color='#0D3B0E', 
                font_weight='bold'
            )],
            showlegend=False, 
            margin=dict(t=10, b=10, l=10, r=10),
            height=230
        )
        st.plotly_chart(fig_donut, use_container_width=True)

elif menu == "Analytics":
    st.markdown('<p class="main-title">📊 Analytics & Logs</p>', unsafe_allow_html=True)
    st.write("Historical telemetry trends.")

elif menu == "Settings":
    st.markdown('<p class="main-title">⚙️ System Configuration</p>', unsafe_allow_html=True)
    st.write("Threshold configurations.")
    