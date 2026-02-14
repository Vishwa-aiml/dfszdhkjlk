import streamlit as st
import pandas as pd
from triage_engine import TriageEngine
from mass_casualty import MassCasualtyEngine
from fortress_mode import FortressMode
from action_generator import ActionGenerator
import time

# Page config
st.set_page_config(
    page_title="Universal Triage Protocol",
    layout="wide",
    initial_sidebar_state="expanded",
    page_icon="🏥"
)

# Custom CSS - Medical Dark Theme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
    
    /* Dark medical theme */
    .stApp {
        background: #0a0e27;
        font-family: 'Inter', sans-serif;
    }
    
    /* Main header - Emergency style */
    .main-header {
        background: linear-gradient(135deg, #1a1f3a 0%, #0a0e27 100%);
        border: 2px solid #ff3366;
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 0 30px rgba(255, 51, 102, 0.3), inset 0 0 20px rgba(255, 51, 102, 0.1);
        position: relative;
        overflow: hidden;
    }
    
    .main-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 51, 102, 0.2), transparent);
        animation: scan 3s infinite;
    }
    
    @keyframes scan {
        0% { left: -100%; }
        100% { left: 100%; }
    }
    
    .main-header h1 {
        margin: 0;
        font-size: 2.8rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 2px;
        text-shadow: 0 0 20px rgba(255, 51, 102, 0.5);
    }
    
    .main-header p {
        margin: 0.8rem 0 0 0;
        font-size: 1rem;
        opacity: 0.8;
        letter-spacing: 1px;
    }
    
    /* Risk level banners - Emergency alert style */
    .risk-banner {
        padding: 2rem;
        border-radius: 15px;
        margin: 1.5rem 0;
        font-size: 2rem;
        font-weight: 800;
        text-align: center;
        text-transform: uppercase;
        letter-spacing: 3px;
        position: relative;
        border: 3px solid;
        box-shadow: 0 0 40px;
    }
    
    .risk-critical {
        background: #1a0a0a;
        color: #ff3366;
        border-color: #ff3366;
        box-shadow: 0 0 40px rgba(255, 51, 102, 0.6);
        animation: criticalPulse 1s infinite;
    }
    
    @keyframes criticalPulse {
        0%, 100% { box-shadow: 0 0 40px rgba(255, 51, 102, 0.6); }
        50% { box-shadow: 0 0 60px rgba(255, 51, 102, 0.9); }
    }
    
    .risk-high {
        background: #1a0f0a;
        color: #ff9933;
        border-color: #ff9933;
        box-shadow: 0 0 40px rgba(255, 153, 51, 0.5);
    }
    
    .risk-medium {
        background: #1a1a0a;
        color: #ffcc33;
        border-color: #ffcc33;
        box-shadow: 0 0 40px rgba(255, 204, 51, 0.4);
    }
    
    .risk-low {
        background: #0a1a0f;
        color: #33ff99;
        border-color: #33ff99;
        box-shadow: 0 0 40px rgba(51, 255, 153, 0.4);
    }
    
    /* Metric cards - Medical monitor style */
    .metric-card {
        background: linear-gradient(135deg, #1a1f3a 0%, #0f1429 100%);
        padding: 1.5rem;
        border-radius: 12px;
        border: 2px solid #2a3f5f;
        margin: 0.5rem 0;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.5), inset 0 1px 0 rgba(255, 255, 255, 0.1);
    }
    
    .metric-card h3 {
        color: #66d9ff;
        font-size: 0.9rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin: 0;
    }
    
    .metric-card h1 {
        color: #ffffff;
        font-size: 2.5rem;
        font-weight: 800;
        margin: 0.5rem 0;
        text-shadow: 0 0 10px rgba(102, 217, 255, 0.5);
    }
    
    /* Fortress mode - Critical system alert */
    .fortress-banner {
        background: #1a0a0a;
        color: #ff3366;
        padding: 1.2rem;
        border-radius: 12px;
        text-align: center;
        font-weight: 800;
        margin: 1rem 0;
        border: 3px solid #ff3366;
        text-transform: uppercase;
        letter-spacing: 2px;
        animation: fortressPulse 2s infinite;
        box-shadow: 0 0 30px rgba(255, 51, 102, 0.5);
    }
    
    @keyframes fortressPulse {
        0%, 100% { 
            box-shadow: 0 0 30px rgba(255, 51, 102, 0.5);
            border-color: #ff3366;
        }
        50% { 
            box-shadow: 0 0 50px rgba(255, 51, 102, 0.8);
            border-color: #ff6699;
        }
    }
    
    /* Section headers - Medical panel style */
    .section-header {
        background: linear-gradient(90deg, #1a1f3a 0%, #2a3f5f 100%);
        color: #66d9ff;
        padding: 1rem 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #66d9ff;
        margin: 1.5rem 0 1rem 0;
        font-size: 1.2rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    }
    
    /* Sidebar - Control panel style */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f1429 0%, #0a0e27 100%);
        border-right: 2px solid #2a3f5f;
    }
    
    [data-testid="stSidebar"] .stMarkdown {
        color: #ffffff;
    }
    
    /* Buttons - Emergency action style */
    .stButton>button {
        background: linear-gradient(135deg, #1a1f3a 0%, #2a3f5f 100%);
        color: #66d9ff;
        border: 2px solid #2a3f5f;
        border-radius: 10px;
        font-weight: 700;
        padding: 0.8rem 1rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, #2a3f5f 0%, #3a4f6f 100%);
        border-color: #66d9ff;
        box-shadow: 0 0 20px rgba(102, 217, 255, 0.5);
        transform: translateY(-2px);
    }
    
    /* Info boxes - Medical alert style */
    .info-box {
        background: linear-gradient(135deg, #0a1a2a 0%, #0f1f2f 100%);
        border-left: 4px solid #66d9ff;
        padding: 1.2rem;
        border-radius: 8px;
        margin: 1rem 0;
        color: #e0e0e0;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    }
    
    .success-box {
        background: linear-gradient(135deg, #0a1a0f 0%, #0f1f1a 100%);
        border-left: 4px solid #33ff99;
        padding: 1.2rem;
        border-radius: 8px;
        margin: 1rem 0;
        color: #e0e0e0;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    }
    
    .warning-box {
        background: linear-gradient(135deg, #1a1a0a 0%, #1f1f0f 100%);
        border-left: 4px solid #ffcc33;
        padding: 1.2rem;
        border-radius: 8px;
        margin: 1rem 0;
        color: #e0e0e0;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    }
    
    .error-box {
        background: linear-gradient(135deg, #1a0a0a 0%, #1f0f0f 100%);
        border-left: 4px solid #ff3366;
        padding: 1.2rem;
        border-radius: 8px;
        margin: 1rem 0;
        color: #e0e0e0;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    }
    
    /* Input fields - Medical device style */
    .stNumberInput input, .stTextInput input, .stSelectbox select {
        background: #1a1f3a !important;
        color: #ffffff !important;
        border: 2px solid #2a3f5f !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
    }
    
    /* Checkboxes and radio buttons */
    .stCheckbox label, .stRadio label {
        color: #e0e0e0 !important;
        font-weight: 600 !important;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Dataframe - Medical data table */
    .dataframe {
        background: #1a1f3a;
        color: #ffffff;
        border-radius: 10px;
        overflow: hidden;
    }
    
    /* Text colors */
    h1, h2, h3, h4, h5, h6, p, span, div {
        color: #e0e0e0;
    }
    
    /* Labels */
    label {
        color: #66d9ff !important;
        font-weight: 600 !important;
        text-transform: uppercase !important;
        font-size: 0.85rem !important;
        letter-spacing: 0.5px !important;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'fortress_active' not in st.session_state:
    st.session_state.fortress_active = False
if 'mode' not in st.session_state:
    st.session_state.mode = "High Resource"

# Initialize engines
triage_engine = TriageEngine()
mass_casualty_engine = MassCasualtyEngine()
fortress_mode = FortressMode()
action_gen = ActionGenerator()

# Sidebar with medical dark theme
st.sidebar.markdown("""
<div style='text-align: center; padding: 1.5rem; background: linear-gradient(135deg, #1a1f3a 0%, #0a0e27 100%); border: 2px solid #ff3366; border-radius: 12px; margin-bottom: 1.5rem; box-shadow: 0 0 20px rgba(255, 51, 102, 0.3);'>
    <h1 style='color: #ff3366; margin: 0; font-size: 2.5rem; font-weight: 800; text-shadow: 0 0 15px rgba(255, 51, 102, 0.5);'>🚑 UTP</h1>
    <p style='color: #66d9ff; margin: 0.5rem 0 0 0; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 2px; font-weight: 600;'>Universal Triage Protocol</p>
</div>
""", unsafe_allow_html=True)

# Mode selector with icons
mode_options = {
    "🏥 High Resource": "High Resource",
    "🌍 Low Resource": "Low Resource", 
    "🚨 Mass Casualty": "Mass Casualty"
}

selected_mode = st.sidebar.radio(
    "**Operating Mode:**",
    list(mode_options.keys()),
    key='mode_display'
)
mode = mode_options[selected_mode]
st.session_state.mode = mode

# Experience level with icons
experience_options = {
    "🎓 Beginner": "Beginner",
    "👨‍⚕️ Intermediate": "Intermediate",
    "🏆 Expert": "Expert"
}

selected_exp = st.sidebar.selectbox(
    "**Clinical Experience:**",
    list(experience_options.keys())
)
experience = experience_options[selected_exp]

st.sidebar.markdown("---")

# Fortress mode controls with better styling
st.sidebar.markdown("**🛡️ System Controls:**")
if st.sidebar.button("🔴 Simulate AI Failure", use_container_width=True, type="secondary"):
    with st.spinner("⚠️ System failure detected... Activating Fortress Mode..."):
        time.sleep(3)
    st.session_state.fortress_active = True
    st.rerun()

if st.session_state.fortress_active:
    st.sidebar.markdown("""
    <div style='background: #ff4b4b; color: white; padding: 0.8rem; border-radius: 8px; text-align: center; font-weight: bold; margin: 0.5rem 0;'>
        🛡️ FORTRESS MODE ACTIVE
    </div>
    """, unsafe_allow_html=True)
    if st.sidebar.button("✅ Restore Full AI", use_container_width=True, type="primary"):
        st.session_state.fortress_active = False
        st.rerun()

st.sidebar.markdown("---")

# Demo cases with better styling
st.sidebar.markdown("**📋 Quick Demo Cases:**")
col1, col2, col3 = st.sidebar.columns(3)
with col1:
    if st.button("💔", use_container_width=True, help="STEMI Case"):
        st.session_state.demo_case = 'stemi'
with col2:
    if st.button("🌍", use_container_width=True, help="Low Resource"):
        st.session_state.demo_case = 'low_resource'
with col3:
    if st.button("🚨", use_container_width=True, help="Mass Casualty"):
        st.session_state.demo_case = 'mass_casualty'

st.sidebar.markdown("---")
st.sidebar.markdown("""
<div style='text-align: center; padding: 0.5rem; font-size: 0.8rem; color: #666;'>
    <p style='margin: 0;'>v1.0 | Hackathon Demo</p>
    <p style='margin: 0;'>Offline • Fast • Reliable</p>
</div>
""", unsafe_allow_html=True)

# Main content header
if st.session_state.fortress_active:
    st.markdown("""
    <div class='fortress-banner'>
        🛡️ FORTRESS MODE ACTIVE - Using simplified vital-sign-only scoring
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class='main-header'>
    <h1>🚨 UNIVERSAL TRIAGE PROTOCOL</h1>
    <p>EMERGENCY MEDICAL TRIAGE • SURVIVAL OPTIMIZATION SYSTEM</p>
</div>
""", unsafe_allow_html=True)

# HIGH RESOURCE MODE
if mode == "High Resource":
    st.markdown("<div class='section-header'>🏥 High Resource Mode</div>", unsafe_allow_html=True)
    st.markdown("<p style='color: #666; margin-bottom: 1.5rem;'>Complete assessment with full vitals and advanced diagnostics</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**👤 Patient Demographics**")
        age = st.number_input("Age", 0, 120, 55, key="age_hr")
        gender = st.selectbox("Gender", ["Male", "Female", "Other"], key="gender_hr")
        st.markdown("**💓 Symptoms**")
        chest_pain = st.checkbox("Chest Pain", key="cp_hr")
        sob = st.checkbox("Shortness of Breath", key="sob_hr")
    
    with col2:
        st.markdown("**🩺 Vital Signs**")
        sbp = st.number_input("Systolic BP (mmHg)", 0, 300, 120, key="sbp_hr")
        dbp = st.number_input("Diastolic BP (mmHg)", 0, 200, 80, key="dbp_hr")
        hr = st.number_input("Heart Rate (bpm)", 0, 300, 80, key="hr_hr")
        rr = st.number_input("Respiratory Rate", 0, 100, 16, key="rr_hr")
    
    with col3:
        st.markdown("**🌡️ Additional Vitals**")
        spo2 = st.number_input("SpO2 (%)", 0, 100, 98, key="spo2_hr")
        temp = st.number_input("Temperature (°C)", 30.0, 45.0, 37.0, key="temp_hr")
        st.markdown("**🔍 Clinical Signs**")
        sweating = st.checkbox("Sweating/Diaphoresis", key="sweat_hr")
        conscious = st.checkbox("Fully Conscious", value=True, key="cons_hr")
    
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔍 Analyze Patient", type="primary", use_container_width=True):
        patient_data = {
            'age': age, 'gender': gender, 'chest_pain': chest_pain,
            'sob': sob, 'sbp': sbp, 'dbp': dbp, 'hr': hr, 'rr': rr,
            'spo2': spo2, 'temp': temp, 'sweating': sweating,
            'conscious': conscious
        }
        
        result = triage_engine.assess_high_resource(
            patient_data, 
            fortress_mode=st.session_state.fortress_active
        )
        
        # Display results with enhanced styling
        st.markdown("---")
        
        # Risk banner with gradient
        risk_classes = {
            'Critical': 'risk-critical',
            'High': 'risk-high',
            'Medium': 'risk-medium',
            'Low': 'risk-low'
        }
        
        risk_icons = {
            'Critical': '🔴',
            'High': '🟠',
            'Medium': '🟡',
            'Low': '🟢'
        }
        
        st.markdown(f"""
        <div class='risk-banner {risk_classes.get(result["risk_level"], "")}'>
            {risk_icons.get(result['risk_level'], '⚪')} RISK LEVEL: {result['risk_level'].upper()}
        </div>
        """, unsafe_allow_html=True)
        
        # Metrics in cards
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div class='metric-card'>
                <h3 style='color: #667eea; margin: 0;'>Risk Score</h3>
                <h1 style='margin: 0.5rem 0;'>{result['risk_score']}<span style='font-size: 1.5rem; color: #666;'>/10</span></h1>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class='metric-card'>
                <h3 style='color: #667eea; margin: 0;'>Confidence</h3>
                <h1 style='margin: 0.5rem 0;'>{result['confidence']}<span style='font-size: 1.5rem; color: #666;'>%</span></h1>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class='metric-card'>
                <h3 style='color: #667eea; margin: 0;'>Time to Deterioration</h3>
                <h1 style='margin: 0.5rem 0; font-size: 1.8rem;'>{result['time_to_deterioration']}</h1>
            </div>
            """, unsafe_allow_html=True)
        
        # Diagnoses
        st.markdown("<div class='section-header'>🔬 Suspected Diagnosis</div>", unsafe_allow_html=True)
        for dx in result['diagnoses']:
            st.markdown(f"<div class='info-box'>• {dx}</div>", unsafe_allow_html=True)
        
        # Action plan
        st.markdown("<div class='section-header'>📋 Clinical Action Plan</div>", unsafe_allow_html=True)
        actions = action_gen.generate_actions(result, experience)
        st.markdown(f"<div class='success-box'>{actions}</div>", unsafe_allow_html=True)
        
        if not st.session_state.fortress_active:
            st.markdown("<div class='section-header'>🧠 Explainability</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='info-box'>{result['explanation']}</div>", unsafe_allow_html=True)

# LOW RESOURCE MODE
elif mode == "Low Resource":
    st.markdown("<div class='section-header'>🌍 Low Resource Mode</div>", unsafe_allow_html=True)
    st.markdown("<p style='color: #666; margin-bottom: 1.5rem;'>Minimal data assessment with proxy indicators</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**👤 Basic Information**")
        age = st.number_input("Age", 0, 120, 35, key="age_lr")
        chief_complaint = st.text_input("Chief Complaint", "Fever and cough", key="cc_lr")
        st.markdown("**🧠 Mental Status**")
        conscious = st.radio("Conscious?", ["Yes", "No", "Altered"], key="cons_lr")
        looks_sick = st.checkbox("Looks Very Sick?", key="sick_lr")
    
    with col2:
        st.markdown("**🩺 Available Vitals**")
        rr = st.number_input("Respiratory Rate (if available)", 0, 100, 0, key="rr_lr")
        has_rr = rr > 0
        st.markdown("**💧 Hydration Status**")
        can_drink = st.checkbox("Can Drink?", value=True, key="drink_lr")
        vomiting = st.checkbox("Vomiting Everything?", key="vomit_lr")
    
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔍 Assess Patient", type="primary", use_container_width=True):
        patient_data = {
            'age': age,
            'chief_complaint': chief_complaint,
            'conscious': conscious,
            'looks_sick': looks_sick,
            'rr': rr if has_rr else None,
            'can_drink': can_drink,
            'vomiting': vomiting
        }
        
        result = triage_engine.assess_low_resource(
            patient_data,
            fortress_mode=st.session_state.fortress_active
        )
        
        st.markdown("---")
        
        # Risk banner
        risk_classes = {
            'Critical': 'risk-critical',
            'High': 'risk-high',
            'Medium': 'risk-medium',
            'Low': 'risk-low'
        }
        
        risk_icons = {
            'Critical': '🔴',
            'High': '🟠',
            'Medium': '🟡',
            'Low': '🟢'
        }
        
        st.markdown(f"""
        <div class='risk-banner {risk_classes.get(result["risk_level"], "")}'>
            {risk_icons.get(result['risk_level'], '⚪')} RISK LEVEL: {result['risk_level'].upper()}
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("<div class='section-header'>🚨 Red Flags</div>", unsafe_allow_html=True)
            for flag in result['red_flags']:
                st.markdown(f"<div class='error-box'>⚠️ {flag}</div>", unsafe_allow_html=True)
        
        with col2:
            st.markdown("<div class='section-header'>⚡ Immediate Actions</div>", unsafe_allow_html=True)
            for action in result['immediate_actions']:
                st.markdown(f"<div class='success-box'>• {action}</div>", unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class='metric-card' style='margin-top: 1.5rem;'>
            <h3 style='color: #667eea; margin: 0;'>Transfer Urgency</h3>
            <h2 style='margin: 0.5rem 0; color: #ff4b4b;'>{result['transfer_urgency']}</h2>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<div class='section-header'>📋 Clinical Guidance</div>", unsafe_allow_html=True)
        actions = action_gen.generate_actions(result, experience)
        st.markdown(f"<div class='info-box'>{actions}</div>", unsafe_allow_html=True)

# MASS CASUALTY MODE
else:
    st.markdown("<div class='section-header'>🚨 Mass Casualty Mode</div>", unsafe_allow_html=True)
    st.markdown("<p style='color: #666; margin-bottom: 1.5rem;'>Survival-optimized triage for multiple patients</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        num_patients = st.slider("Number of Patients", 5, 50, 20, key="num_pat")
    with col2:
        severity_mix = st.selectbox("Severity Mix", ["Balanced", "Mostly Minor", "Mostly Severe"], key="sev_mix")
    
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🚨 Generate Mass Casualty Scenario", type="primary", use_container_width=True):
        with st.spinner("🔄 Generating patients and calculating survival optimization..."):
            patients = mass_casualty_engine.generate_patients(num_patients, severity_mix)
            results = mass_casualty_engine.calculate_survival_delta(
                patients,
                fortress_mode=st.session_state.fortress_active
            )
            st.session_state.mass_casualty_results = results
    
    if 'mass_casualty_results' in st.session_state:
        results = st.session_state.mass_casualty_results
        
        st.markdown("---")
        
        # Summary metrics with enhanced cards
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div class='metric-card' style='border-left-color: #667eea;'>
                <h4 style='color: #667eea; margin: 0; font-size: 0.9rem;'>Total Patients</h4>
                <h1 style='margin: 0.5rem 0; color: #333;'>{results['total_patients']}</h1>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class='metric-card' style='border-left-color: #26de81;'>
                <h4 style='color: #26de81; margin: 0; font-size: 0.9rem;'>Lives Saved (Optimized)</h4>
                <h1 style='margin: 0.5rem 0; color: #26de81;'>{results['lives_saved_optimized']}</h1>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class='metric-card' style='border-left-color: #ff9800;'>
                <h4 style='color: #ff9800; margin: 0; font-size: 0.9rem;'>Lives Saved (Baseline)</h4>
                <h1 style='margin: 0.5rem 0; color: #ff9800;'>{results['lives_saved_baseline']}</h1>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            delta = results['lives_saved_optimized'] - results['lives_saved_baseline']
            st.markdown(f"""
            <div class='metric-card' style='border-left-color: #ff4b4b; background: linear-gradient(135deg, #fff5f5 0%, #ffe5e5 100%);'>
                <h4 style='color: #ff4b4b; margin: 0; font-size: 0.9rem;'>Additional Lives ⭐</h4>
                <h1 style='margin: 0.5rem 0; color: #ff4b4b;'>+{delta:.1f}</h1>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown("<div class='section-header'>📊 Prioritized Patient List</div>", unsafe_allow_html=True)
        
        df = results['patient_dataframe']
        
        # Enhanced dataframe display
        st.dataframe(
            df,
            use_container_width=True,
            height=600,
            column_config={
                "Rank": st.column_config.NumberColumn("Rank", help="Priority ranking"),
                "Patient ID": st.column_config.TextColumn("Patient ID"),
                "Age": st.column_config.NumberColumn("Age"),
                "Injury": st.column_config.TextColumn("Injury"),
                "Survival w/o Care": st.column_config.TextColumn("Survival w/o Care"),
                "Survival w/ Care": st.column_config.TextColumn("Survival w/ Care"),
                "Priority Score": st.column_config.TextColumn("Priority Score"),
                "Category": st.column_config.TextColumn("Category", help="Triage category")
            }
        )
        
        st.markdown("---")
        st.markdown("<div class='section-header'>📈 Survival Optimization Analysis</div>", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class='info-box'>
                <h4 style='margin-top: 0;'>Algorithm:</h4>
                <pre style='background: #f5f5f5; padding: 1rem; border-radius: 5px; overflow-x: auto;'>
For each patient:
  survival_without = baseline probability
  survival_with = improved probability
  priority_score = survival_with - survival_without

Sort by priority_score (descending)
Allocate resources to highest delta first
                </pre>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("<div class='success-box'><h4 style='margin-top: 0;'>Category Distribution:</h4>", unsafe_allow_html=True)
            category_counts = df['Category'].value_counts()
            for cat, count in category_counts.items():
                color_map = {'Red': '#ff4b4b', 'Yellow': '#ffa500', 'Green': '#26de81', 'Black': '#333'}
                st.markdown(f"<p style='margin: 0.5rem 0;'><span style='color: {color_map.get(cat, '#666')}; font-weight: bold;'>{cat}:</span> {count} patients</p>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")
st.markdown("""
<div style='text-align: center; padding: 1rem; color: #666; font-size: 0.9rem;'>
    <p style='margin: 0;'>Universal Triage Protocol v1.0 | Hackathon Demo</p>
    <p style='margin: 0.5rem 0 0 0;'>🛡️ Fortress Mode • ⚡ <1s Response • 🌐 Offline Capable</p>
</div>
""", unsafe_allow_html=True)
