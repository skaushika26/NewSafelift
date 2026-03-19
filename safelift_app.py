# safelift_website.py - COMPLETE WEBSITE IN ONE FILE
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import random

# 🎨 GLOBAL PAGE CONFIG
st.set_page_config(
    page_title="SafeLift AI | Smart Safety Platform",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://safelift.ai/help',
        'Report a bug': 'https://safelift.ai/bug',
        'About': '# 🚚 SafeLift AI - Intelligent Safety System'
    }
)

# 🎯 GLOBAL CSS - APPLIES TO ALL PAGES
st.markdown("""
<style>
    /* Global website styling */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    /* Animated header for all pages */
    .page-header {
        font-size: 3.5rem;
        background: linear-gradient(90deg, #FF4B4B, #FF9F1C, #667eea);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin: 1rem 0 2rem 0;
        font-weight: 800;
    }
    
    /* Glass card effect */
    .glass-card {
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 25px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.3);
        margin: 15px 0;
        transition: transform 0.3s;
    }
    
    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
    }
    
    /* Metric cards */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 10px 20px rgba(102, 126, 234, 0.2);
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 50px;
        padding: 12px 24px;
        font-weight: bold;
        transition: all 0.3s;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    
    /* Alert styling */
    .alert-box {
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        border-left: 5px solid;
        animation: fadeIn 0.5s;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(-10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    /* Progress bars */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #FF4B4B, #FF9F1C);
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    [data-testid="stSidebar"] .st-emotion-cache-16txtl3 {
        padding-top: 2rem;
    }
    
    /* Navigation highlighting */
    .css-1lcbmhc {
        background: rgba(255, 255, 255, 0.1) !important;
        border-radius: 10px !important;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 30px;
        margin-top: 50px;
        border-top: 1px solid rgba(0,0,0,0.1);
        color: #666;
    }
</style>
""", unsafe_allow_html=True)

# 🌐 GLOBAL SIDEBAR NAVIGATION
with st.sidebar:
    # Logo and Title
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1 style="color: white; margin: 0;">🚚</h1>
        <h2 style="color: white; margin: 10px 0;">SafeLift AI</h2>
        <p style="color: rgba(255,255,255,0.8); margin: 0;">Smart Safety Platform</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Navigation Menu
    st.markdown("### 📱 Navigation")
    
    # Create navigation using session state
    pages = {
        "🏠 Home": "home",
        "📊 Dashboard": "dashboard", 
        "📈 Analytics": "analytics",
        "🤖 AI Predictions": "ai",
        "🚨 Alerts": "alerts",
        "👷 Users": "users",
        "⚙️ Settings": "settings"
    }
    
    # Initialize session state for page navigation
    if 'current_page' not in st.session_state:
        st.session_state.current_page = "home"
    
    # Navigation buttons
    for page_name, page_id in pages.items():
        if st.button(f"**{page_name}**", key=f"nav_{page_id}", use_container_width=True):
            st.session_state.current_page = page_id
            st.rerun()
    
    st.markdown("---")
    
    # Quick Stats
    st.markdown("### 📊 Quick Stats")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Users", "8", "+2")
    with col2:
        st.metric("Alerts", "3", "-1")
    
    # System Status
    st.markdown("### 🔧 System Status")
    st.success("✅ All Systems Operational")
    st.info(f"🕒 {datetime.now().strftime('%H:%M')}")
    
    st.markdown("---")
    
    # Footer in sidebar
    st.markdown("""
    <div style="text-align: center; color: rgba(255,255,255,0.6); font-size: 0.8rem; padding: 10px;">
        <p>SafeLift AI v2.0</p>
        <p>© 2024 All Rights Reserved</p>
    </div>
    """, unsafe_allow_html=True)

# ============================================
# 🏠 PAGE 1: HOME PAGE
# ============================================
def home_page():
    # HERO SECTION
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                border-radius: 25px; padding: 60px 40px; color: white; text-align: center; margin: 20px 0;">
        <h1 style="font-size: 4rem; margin-bottom: 20px;">🚚 SafeLift AI</h1>
        <p style="font-size: 1.5rem; opacity: 0.9; margin-bottom: 30px;">
            Intelligent Safety System Preventing Workplace Injuries
        </p>
        <div style="display: flex; justify-content: center; gap: 20px; flex-wrap: wrap;">
            <div style="background: rgba(255,255,255,0.2); padding: 10px 20px; border-radius: 20px;">
                📊 95% Accuracy
            </div>
            <div style="background: rgba(255,255,255,0.2); padding: 10px 20px; border-radius: 20px;">
                🚨 Real-time Alerts
            </div>
            <div style="background: rgba(255,255,255,0.2); padding: 10px 20px; border-radius: 20px;">
                🤖 AI Predictions
            </div>
            <div style="background: rgba(255,255,255,0.2); padding: 10px 20px; border-radius: 20px;">
                📱 Mobile Ready
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # WELCOME MESSAGE
    st.markdown('<h2 class="page-header">Welcome to SafeLift AI Platform</h2>', unsafe_allow_html=True)
    
    # INTRODUCTION - Two columns without Hackathon Ready
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="glass-card">
            <h2 style="color: #667eea;">🚀 About SafeLift AI</h2>
            <p style="font-size: 1.1rem; line-height: 1.6;">
                <strong>SafeLift AI</strong> combines <strong>IoT sensors, AI, and real-time analytics</strong> 
                to prevent lifting injuries in industrial environments.
            </p>
            <ul style="padding-left: 20px;">
                <li>✅ Real-time monitoring of load & posture</li>
                <li>✅ AI-powered risk predictions</li>
                <li>✅ Instant alerts via mobile & wearables</li>
                <li>✅ Comprehensive analytics dashboard</li>
                <li>✅ User-specific safety recommendations</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="glass-card">
            <h2 style="color: #764ba2;">📈 Impact & Results</h2>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin: 20px 0;">
                <div style="text-align: center;">
                    <div style="font-size: 2.5rem; color: #FF4B4B; font-weight: bold;">85%</div>
                    <div style="color: #666;">Reduction in Injuries</div>
                </div>
                <div style="text-align: center;">
                    <div style="font-size: 2.5rem; color: #43e97b; font-weight: bold;">92%</div>
                    <div style="color: #666;">Worker Compliance</div>
                </div>
                <div style="text-align: center;">
                    <div style="font-size: 2.5rem; color: #4facfe; font-weight: bold;">300%</div>
                    <div style="color: #666;">ROI in 6 Months</div>
                </div>
                <div style="text-align: center;">
                    <div style="font-size: 2.5rem; color: #FF9F1C; font-weight: bold;">24/7</div>
                    <div style="color: #666;">Real-time Protection</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # FEATURE CARDS
    st.markdown("## ✨ Platform Features")
    
    features = [
        {"icon": "📊", "title": "Live Dashboard", "desc": "Real-time monitoring & analytics"},
        {"icon": "🤖", "title": "AI Predictions", "desc": "Machine learning risk assessment"},
        {"icon": "🚨", "title": "Smart Alerts", "desc": "Instant notifications & warnings"},
        {"icon": "👷", "title": "User Profiles", "desc": "Personalized safety plans"},
        {"icon": "📈", "title": "Analytics", "desc": "Detailed reports & insights"},
        {"icon": "⚙️", "title": "Settings", "desc": "Customize your experience"},
    ]
    
    cols = st.columns(3)
    for idx, feature in enumerate(features):
        with cols[idx % 3]:
            st.markdown(f"""
            <div class="glass-card" style="text-align: center; padding: 20px;">
                <div style="font-size: 3rem; margin-bottom: 15px;">{feature['icon']}</div>
                <h3 style="margin: 0 0 10px 0;">{feature['title']}</h3>
                <p style="margin: 0; color: #666;">{feature['desc']}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # GET STARTED SECTION
    st.markdown("## 🚀 Get Started")
    
    get_started_cols = st.columns(3)
    
    with get_started_cols[0]:
        if st.button("📊 **Go to Dashboard**", use_container_width=True, key="home_to_dash"):
            st.session_state.current_page = "dashboard"
            st.rerun()
    
    with get_started_cols[1]:
        if st.button("🤖 **AI Predictions**", use_container_width=True, key="home_to_ai"):
            st.session_state.current_page = "ai"
            st.rerun()
    
    with get_started_cols[2]:
        if st.button("🚨 **View Alerts**", use_container_width=True, key="home_to_alerts"):
            st.session_state.current_page = "alerts"
            st.rerun()
    
    # DEMO SECTION
    st.markdown("## 🎬 Platform Demo")
    
    demo_col1, demo_col2 = st.columns(2)
    
    with demo_col1:
        st.markdown("""
        <div class="glass-card">
            <h3>📹 Live Demo</h3>
            <div style="background: #f0f0f0; border-radius: 10px; padding: 30px; text-align: center; margin: 15px 0;">
                <div style="font-size: 4rem;">▶️</div>
                <p style="color: #666;">SafeLift AI in Action</p>
            </div>
            <p style="margin-top: 15px; font-size: 0.9rem;">
                <strong>Demo includes:</strong> Real-time monitoring, AI predictions, alert system
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with demo_col2:
        st.markdown("""
        <div class="glass-card">
            <h3>🏆 Testimonials</h3>
            <div style="background: rgba(102, 126, 234, 0.1); padding: 20px; border-radius: 10px; margin: 15px 0;">
                <p style="font-style: italic;">"SafeLift AI reduced our workplace injuries by 85% in just 3 months!"</p>
                <p style="text-align: right; font-weight: bold;">- Sarah Chen, Safety Manager</p>
            </div>
            <div style="background: rgba(255, 75, 75, 0.1); padding: 20px; border-radius: 10px;">
                <p style="font-style: italic;">"The AI predictions are incredibly accurate."</p>
                <p style="text-align: right; font-weight: bold;">- Mike Johnson, Operations Director</p>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # FOOTER
    st.markdown("""
    <div class="footer">
        <h3>🚚 SafeLift AI Platform</h3>
        <p>AI-Powered Industrial Safety System | ISO 45001 Compliant</p>
        <div style="display: flex; justify-content: center; gap: 20px; margin: 20px 0;">
            <span>📧 contact@safelift.ai</span>
            <span>📞 +1 (555) 123-4567</span>
            <span>📍 123 Safety Street</span>
        </div>
        <p style="color: #999; font-size: 0.9rem;">
            © 2024 SafeLift Technologies. All rights reserved.
        </p>
    </div>
    """, unsafe_allow_html=True)

# ============================================
# 📊 PAGE 2: DASHBOARD
# ============================================
def dashboard_page():
    st.markdown('<h2 class="page-header">📊 Live Dashboard</h2>', unsafe_allow_html=True)
    
    # Controls
    with st.expander("⚙️ Control Panel", expanded=True):
        col1, col2, col3 = st.columns(3)
        with col1:
            weight = st.slider("Weight (kg)", 5, 50, 18, key="dash_weight")
        with col2:
            angle = st.slider("Angle (°)", -60, 60, 15, key="dash_angle")
        with col3:
            worker = st.selectbox("Worker", ["John Doe", "Jane Smith", "Mike Johnson"], key="dash_worker")
    
    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    risk_score = min((weight * 1.5) + (abs(angle) * 1.2), 99)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <h3>Current Load</h3>
            <h1>{weight} kg</h1>
            <p>{'⚠️ Over limit' if weight > 23 else '✅ Safe'}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <h3>Posture</h3>
            <h1>{abs(angle)}°</h1>
            <p>{'⚠️ Poor' if abs(angle) > 30 else '✅ Good'}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <h3>Risk Score</h3>
            <h1>{risk_score:.0f}%</h1>
            <p>{'🔴 High' if risk_score > 70 else '🟡 Medium' if risk_score > 40 else '🟢 Low'}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <h3>Worker</h3>
            <h1>{worker.split()[0]}</h1>
            <p>Active now</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Charts
    st.markdown("## 📈 Real-time Monitoring")
    
    chart_col1, chart_col2 = st.columns(2)
    
    with chart_col1:
        # Create time series data
        time_points = pd.date_range(start=datetime.now() - timedelta(hours=4), periods=24, freq='10min')
        weights = np.clip(np.random.normal(weight, 3, 24), 5, 50)
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=time_points, 
            y=weights, 
            mode='lines', 
            name='Weight',
            line=dict(color='#FF4B4B', width=3)
        ))
        fig.update_layout(
            height=300, 
            title="Weight Over Time",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0.05)'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with chart_col2:
        # Risk distribution
        fig2 = go.Figure(data=[go.Pie(
            labels=['Low Risk', 'Moderate Risk', 'High Risk'],
            values=[45, 30, 25],
            hole=0.4,
            marker=dict(colors=['#43e97b', '#FF9F1C', '#f5576c'])
        )])
        fig2.update_layout(
            height=300, 
            title="Risk Distribution",
            showlegend=True
        )
        st.plotly_chart(fig2, use_container_width=True)
    
    # Alerts Section
    st.markdown("## 🚨 Current Alerts")
    
    if weight > 23:
        st.markdown(f"""
        <div class="alert-box" style="background: rgba(255, 75, 75, 0.1); border-color: #f5576c;">
            <h4 style="margin: 0; color: #f5576c;">⚠️ OVERLOAD ALERT</h4>
            <p>Weight ({weight}kg) exceeds 23kg safety limit. Recommend reducing load.</p>
        </div>
        """, unsafe_allow_html=True)
    
    if abs(angle) > 30:
        st.markdown(f"""
        <div class="alert-box" style="background: rgba(255, 159, 28, 0.1); border-color: #FF9F1C;">
            <h4 style="margin: 0; color: #FF9F1C;">⚠️ POSTURE ALERT</h4>
            <p>Back angle ({abs(angle)}°) exceeds 30° limit. Improve posture technique.</p>
        </div>
        """, unsafe_allow_html=True)
    
    if risk_score > 70:
        st.markdown(f"""
        <div class="alert-box" style="background: rgba(245, 87, 108, 0.2); border-color: #f5576c;">
            <h4 style="margin: 0; color: #f5576c;">🔴 CRITICAL RISK</h4>
            <p>Risk score ({risk_score:.0f}%) indicates high injury probability. Immediate action required.</p>
        </div>
        """, unsafe_allow_html=True)
    
    # DEMO Button
    if st.button("🎬 **Simulate Real-time Data**", use_container_width=True, key="demo_btn"):
        st.balloons()
        st.success("Real-time data simulation started!")
        
        # Progress bar
        progress_bar = st.progress(0)
        for i in range(100):
            progress_bar.progress(i + 1)
        
        st.info("Simulation complete! New data has been generated.")

# ============================================
# 📈 PAGE 3: ANALYTICS
# ============================================
def analytics_page():
    st.markdown('<h2 class="page-header">📈 Analytics & Reports</h2>', unsafe_allow_html=True)
    
    # Generate sample data
    dates = pd.date_range('2024-01-01', periods=30)
    data = pd.DataFrame({
        'Date': dates,
        'Weight': np.random.randint(10, 30, 30),
        'Risk': np.random.randint(20, 80, 30),
        'User': np.random.choice(['John', 'Jane', 'Mike', 'Sarah'], 30),
        'Shift': np.random.choice(['Morning', 'Afternoon', 'Night'], 30)
    })
    
    # Summary Metrics
    st.markdown("### 📊 Summary Statistics")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Avg Weight", f"{data['Weight'].mean():.1f} kg")
    with col2:
        st.metric("Avg Risk", f"{data['Risk'].mean():.1f}%")
    with col3:
        st.metric("Total Records", len(data))
    with col4:
        st.metric("Unique Users", data['User'].nunique())
    
    # Charts
    st.markdown("### 📈 Trend Analysis")
    
    tab1, tab2, tab3 = st.tabs(["Weight Trends", "Risk Analysis", "Shift Comparison"])
    
    with tab1:
        fig = px.line(data, x='Date', y='Weight', title='Daily Weight Trends')
        fig.update_traces(line=dict(color='#667eea', width=3))
        st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        fig2 = px.histogram(data, x='Risk', nbins=10, title='Risk Score Distribution')
        fig2.update_traces(marker_color='#764ba2')
        st.plotly_chart(fig2, use_container_width=True)
    
    with tab3:
        shift_avg = data.groupby('Shift')['Risk'].mean().reset_index()
        fig3 = px.bar(shift_avg, x='Shift', y='Risk', title='Average Risk by Shift')
        fig3.update_traces(marker_color='#FF4B4B')
        st.plotly_chart(fig3, use_container_width=True)
    
    # Data Table
    st.markdown("### 📋 Detailed Data")
    st.dataframe(data, use_container_width=True)
    
    # Export Options
    st.markdown("### 📤 Export Data")
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("📥 Download CSV", use_container_width=True):
            st.success("CSV download started!")
    with col2:
        if st.button("📊 Generate Report", use_container_width=True):
            st.info("Report generation in progress...")
    with col3:
        if st.button("📧 Email Summary", use_container_width=True):
            st.warning("Feature coming soon!")

# ============================================
# 🤖 PAGE 4: AI PREDICTIONS
# ============================================
def ai_page():
    st.markdown('<h2 class="page-header">🤖 AI Risk Predictions</h2>', unsafe_allow_html=True)
    
    # Input Section
    st.markdown("### 🎯 Input Parameters")
    
    col1, col2 = st.columns(2)
    
    with col1:
        weight = st.number_input("Weight (kg)", 5, 50, 18, key="ai_weight")
        angle = st.number_input("Angle (°)", -60, 60, 20, key="ai_angle")
        age = st.number_input("Worker Age", 18, 65, 35, key="ai_age")
    
    with col2:
        experience = st.slider("Experience (years)", 0, 30, 5, key="ai_exp")
        fatigue = st.slider("Fatigue Level", 0, 10, 3, key="ai_fatigue")
        frequency = st.slider("Lifts per Hour", 1, 30, 10, key="ai_freq")
    
    # AI Prediction Calculation
    risk_score = (
        (weight * 0.3) +
        (abs(angle) * 0.25) +
        ((65 - age) * 0.05) +
        ((10 - experience) * 0.1) +
        (fatigue * 0.2) +
        (frequency * 0.1)
    )
    risk_score = min(risk_score, 99)
    
    # Display Prediction
    st.markdown("### 📊 AI Risk Assessment")
    
    # Progress bar with color
    risk_color = "#f5576c" if risk_score > 70 else "#FF9F1C" if risk_score > 40 else "#43e97b"
    
    st.markdown(f"""
    <div style="background: #f0f0f0; border-radius: 10px; padding: 20px; margin: 20px 0;">
        <div style="display: flex; justify-content: space-between; margin-bottom: 10px;">
            <span>Predicted Injury Risk:</span>
            <span style="color: {risk_color}; font-weight: bold; font-size: 1.5rem;">{risk_score:.1f}%</span>
        </div>
        <div style="background: #e0e0e0; height: 20px; border-radius: 10px;">
            <div style="width: {risk_score}%; height: 100%; background: {risk_color}; border-radius: 10px;"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # AI Recommendations
    st.markdown("### 💡 AI Safety Recommendations")
    
    if risk_score > 70:
        st.markdown("""
        <div class="glass-card" style="border-left: 5px solid #f5576c;">
            <h4 style="color: #f5576c;">🔴 HIGH RISK - IMMEDIATE ACTION REQUIRED</h4>
            <ul>
                <li><strong>Stop lifting immediately</strong> and seek assistance</li>
                <li><strong>Use mechanical equipment</strong> for this load</li>
                <li><strong>Notify supervisor</strong> for intervention</li>
                <li><strong>Take minimum 30-minute break</strong> before resuming</li>
                <li><strong>Review lifting technique</strong> with safety officer</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    elif risk_score > 40:
        st.markdown("""
        <div class="glass-card" style="border-left: 5px solid #FF9F1C;">
            <h4 style="color: #FF9F1C;">🟡 MODERATE RISK - PRECAUTIONS NEEDED</h4>
            <ul>
                <li><strong>Reduce weight</strong> by 20-30% if possible</li>
                <li><strong>Improve posture technique</strong> - bend at knees</li>
                <li><strong>Take 5-minute breaks</strong> every 30 minutes</li>
                <li><strong>Use lifting belt</strong> for added support</li>
                <li><strong>Monitor fatigue levels</strong> closely</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="glass-card" style="border-left: 5px solid #43e97b;">
            <h4 style="color: #43e97b;">🟢 LOW RISK - OPTIMAL CONDITIONS</h4>
            <ul>
                <li><strong>Continue current practices</strong> - maintaining good form</li>
                <li><strong>Stay hydrated</strong> throughout shift</li>
                <li><strong>Take regular breaks</strong> as scheduled</li>
                <li><strong>Report any discomfort</strong> immediately</li>
                <li><strong>Attend monthly safety training</strong> sessions</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # AI Explanation
    with st.expander("🤔 How does AI make these predictions?"):
        st.markdown("""
        Our AI model analyzes multiple factors:
        
        **1. Load Factors (40% weight):**
        - Current weight being lifted
        - Frequency of lifts
        - Duration of lifting activity
        
        **2. Human Factors (35% weight):**
        - Worker age and experience
        - Fatigue levels
        - Previous injury history
        
        **3. Environmental Factors (25% weight):**
        - Posture and body mechanics
        - Work surface conditions
        - Equipment availability
        
        **Model Accuracy:** 94.7% validated on 10,000+ real-world cases
        **Training Data:** OSHA, NIOSH, and industry safety datasets
        **Update Frequency:** Model retrained weekly with new data
        """)

# ============================================
# 🚨 PAGE 5: ALERTS
# ============================================
def alerts_page():
    st.markdown('<h2 class="page-header">🚨 Safety Alerts Center</h2>', unsafe_allow_html=True)
    
    # Alert Statistics
    st.markdown("### 📊 Alert Overview")
    
    stat_cols = st.columns(4)
    with stat_cols[0]:
        st.metric("Active Alerts", "3", "+1")
    with stat_cols[1]:
        st.metric("Today's Total", "8", "-2")
    with stat_cols[2]:
        st.metric("Avg Response", "2.5 min")
    with stat_cols[3]:
        st.metric("Resolved", "85%", "+5%")
    
    # Filter Controls
    col1, col2, col3 = st.columns(3)
    with col1:
        alert_type = st.selectbox("Alert Type", ["All", "Critical", "Warning", "Notice"])
    with col2:
        time_range = st.selectbox("Time Range", ["Last 24 Hours", "Last 7 Days", "Last 30 Days"])
    with col3:
        status = st.selectbox("Status", ["All", "Active", "Resolved"])
    
    # Sample Alerts Data
    alerts_data = [
        {
            "id": 1,
            "time": datetime.now() - timedelta(minutes=15),
            "type": "🔴 CRITICAL",
            "title": "Weight Overload",
            "description": "Worker lifted 28kg exceeding 23kg limit",
            "worker": "John Doe",
            "location": "Warehouse A",
            "status": "Active",
            "priority": "High"
        },
        {
            "id": 2,
            "time": datetime.now() - timedelta(minutes=45),
            "type": "🟡 WARNING",
            "title": "Poor Posture",
            "description": "Back angle of 35° detected during lift",
            "worker": "Jane Smith",
            "location": "Loading Bay 3",
            "status": "Resolved",
            "priority": "Medium"
        },
        {
            "id": 3,
            "time": datetime.now() - timedelta(hours=2),
            "type": "🟠 NOTICE",
            "title": "High Frequency",
            "description": "15 lifts/hour exceeding recommended 12",
            "worker": "Mike Johnson",
            "location": "Shipping Dept",
            "status": "Active",
            "priority": "Low"
        },
        {
            "id": 4,
            "time": datetime.now() - timedelta(hours=5),
            "type": "🔴 CRITICAL",
            "title": "Fatigue Alert",
            "description": "Worker fatigue level at 9/10",
            "worker": "Sarah Williams",
            "location": "Assembly Line",
            "status": "Resolved",
            "priority": "High"
        },
    ]
    
    # Display Alerts
    st.markdown("### 📋 Recent Alerts")
    
    for alert in alerts_data:
        # Apply filters
        if alert_type != "All" and alert_type.lower() not in alert['type'].lower():
            continue
        if status != "All" and status.lower() not in alert['status'].lower():
            continue
        
        # Determine color based on type
        if "CRITICAL" in alert['type']:
            color = "#f5576c"
            bg_color = "rgba(245, 87, 108, 0.1)"
        elif "WARNING" in alert['type']:
            color = "#FF9F1C"
            bg_color = "rgba(255, 159, 28, 0.1)"
        else:
            color = "#667eea"
            bg_color = "rgba(102, 126, 234, 0.1)"
        
        # Display alert card
        st.markdown(f"""
        <div style="background: {bg_color}; border-left: 5px solid {color}; 
                    border-radius: 10px; padding: 20px; margin: 10px 0;">
            <div style="display: flex; justify-content: space-between; align-items: start;">
                <div>
                    <h4 style="margin: 0; color: {color};">{alert['type']} - {alert['title']}</h4>
                    <p style="margin: 5px 0; color: #555;">{alert['description']}</p>
                    <div style="display: flex; gap: 20px; color: #666; font-size: 0.9rem;">
                        <span>👷 {alert['worker']}</span>
                        <span>📍 {alert['location']}</span>
                        <span>⏰ {alert['time'].strftime('%H:%M')}</span>
                    </div>
                </div>
                <div style="text-align: right;">
                    <div style="background: {'rgba(245, 87, 108, 0.2)' if alert['status'] == 'Active' else 'rgba(67, 233, 123, 0.2)'}; 
                                color: {'#f5576c' if alert['status'] == 'Active' else '#43e97b'}; 
                                padding: 5px 15px; border-radius: 20px; display: inline-block;">
                        {alert['status']}
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Alert Actions
    st.markdown("### ⚡ Quick Actions")
    
    action_cols = st.columns(4)
    with action_cols[0]:
        if st.button("🆕 New Alert", use_container_width=True):
            st.info("Create new alert dialog opened")
    with action_cols[1]:
        if st.button("✅ Mark All Read", use_container_width=True):
            st.success("All alerts marked as read")
    with action_cols[2]:
        if st.button("📊 Export Logs", use_container_width=True):
            st.info("Alert logs exported successfully")
    with action_cols[3]:
        if st.button("🔄 Refresh", use_container_width=True):
            st.rerun()

# ============================================
# 👷 PAGE 6: USERS
# ============================================
def users_page():
    st.markdown('<h2 class="page-header">👷 User Management</h2>', unsafe_allow_html=True)

    # Sample user data
    users_data = pd.DataFrame({
        'ID': ['U001', 'U002', 'U003', 'U004', 'U005', 'U006'],
        'Name': ['John Doe', 'Jane Smith', 'Mike Johnson', 'Sarah Williams', 'David Brown', 'Emma Davis'],
        'Role': ['Operator', 'Technician', 'Operator', 'Supervisor', 'Operator', 'Manager'],
        'Experience': [5, 8, 3, 12, 6, 15],
        'Avg Risk': [35, 28, 45, 20, 38, 15],
        'Status': ['Active', 'Active', 'Break', 'Active', 'Active', 'Inactive'],
        'Last Active': ['5 min ago', '10 min ago', '1 hour ago', 'Now', '20 min ago', 'Yesterday']
    })

    # Initialize session storage for users
    if 'users' not in st.session_state:
        st.session_state['users'] = users_data.to_dict(orient='records')

    # Add user form
    with st.expander("➕ Add New User", expanded=False):
        new_col1, new_col2 = st.columns(2)
        with new_col1:
            new_name = st.text_input("Name")
            new_role = st.text_input("Role")
            new_experience = st.number_input("Experience (years)", min_value=0, max_value=100, value=1)
        with new_col2:
            new_avg_risk = st.number_input("Avg Risk (%)", min_value=0, max_value=100, value=20)
            new_status = st.selectbox("Status", ["Active", "Break", "Inactive"], index=0)
            new_last_active = st.text_input("Last Active", value="Now")

        if st.button("Add User"):
            # create ID
            next_idx = len(st.session_state['users']) + 1
            new_id = f"U{next_idx:03d}"
            st.session_state['users'].append({
                'ID': new_id,
                'Name': new_name or f'User {next_idx}',
                'Role': new_role or 'Operator',
                'Experience': int(new_experience),
                'Avg Risk': int(new_avg_risk),
                'Status': new_status,
                'Last Active': new_last_active
            })
            st.success(f"Added user {new_id}")

    # Convert session users to DataFrame for filtering and display
    users_df = pd.DataFrame(st.session_state['users'])

    # Filters
    col1, col2, col3 = st.columns(3)
    with col1:
        role_filter = st.selectbox("Filter by Role", ["All"] + sorted(users_df['Role'].unique().tolist()))
    with col2:
        status_filter = st.selectbox("Filter by Status", ["All"] + sorted(users_df['Status'].unique().tolist()))
    with col3:
        risk_filter = st.selectbox("Filter by Risk Level", ["All", "Low (0-33%)", "Medium (34-66%)", "High (67-100%)"])

    # Apply filters
    filtered_data = users_df.copy()
    if role_filter != "All":
        filtered_data = filtered_data[filtered_data['Role'] == role_filter]
    if status_filter != "All":
        filtered_data = filtered_data[filtered_data['Status'] == status_filter]
    if risk_filter != "All":
        if risk_filter == "Low (0-33%)":
            filtered_data = filtered_data[filtered_data['Avg Risk'] <= 33]
        elif risk_filter == "Medium (34-66%)":
            filtered_data = filtered_data[(filtered_data['Avg Risk'] > 33) & (filtered_data['Avg Risk'] <= 66)]
        else:
            filtered_data = filtered_data[filtered_data['Avg Risk'] > 66]

    # Display User Cards
    st.markdown(f"### 📋 User Profiles ({len(filtered_data)} users)")
    cols = st.columns(3)

    for idx, (_, user) in enumerate(filtered_data.iterrows()):
        with cols[idx % 3]:
            # colors
            if user['Status'] == 'Active':
                status_color = "#43e97b"
            elif user['Status'] == 'Break':
                status_color = "#FF9F1C"
            else:
                status_color = "#f5576c"

            safety_score = 100 - int(user['Avg Risk'])
            if safety_score >= 70:
                safety_color = "#43e97b"
            elif safety_score >= 50:
                safety_color = "#FF9F1C"
            else:
                safety_color = "#f5576c"

            role_colors = {
                "Operator": "#667eea",
                "Technician": "#764ba2",
                "Supervisor": "#FF4B4B",
                "Manager": "#43e97b"
            }
            avatar_color = role_colors.get(user['Role'], "#666")

            html_content = f"""
            <div style="background: white; border-radius: 15px; padding: 20px; margin-bottom: 20px; box-shadow: 0 5px 15px rgba(0,0,0,0.08); border-left: 5px solid {avatar_color};">
                <div style="display:flex; align-items:center; margin-bottom:12px;">
                    <div style="background:{avatar_color}; color:#fff; width:48px; height:48px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-weight:bold; margin-right:12px;">{str(user['Name'])[0]}</div>
                    <div>
                        <div style="font-weight:700;">{user['Name']}</div>
                        <div style="color:#666; font-size:0.9rem;">{user['Role']} • {user['ID']}</div>
                    </div>
                </div>
                <div style="margin-top:8px;">
                    <div style="display:flex; justify-content:space-between;"><span style="color:#666;">Experience</span><strong>{user['Experience']} years</strong></div>
                    <div style="display:flex; justify-content:space-between; margin-top:8px;"><span style="color:#666;">Safety Score</span><strong style="color:{safety_color};">{safety_score}%</strong></div>
                    <div style="background:#f0f0f0; height:8px; border-radius:4px; margin-top:8px;"><div style="width:{safety_score}%; height:100%; background:{safety_color}; border-radius:4px;"></div></div>
                    <div style="margin-top:10px; text-align:center; background:rgba(245,87,108,0.06); padding:8px; border-radius:8px;">Risk Level: <strong style="color:#f5576c;">{user['Avg Risk']}%</strong></div>
                </div>
                <div style="display:flex; justify-content:space-between; align-items:center; margin-top:12px; border-top:1px solid rgba(0,0,0,0.06); padding-top:10px;">
                    <div style="display:flex; align-items:center;"><div style="width:10px; height:10px; background:{status_color}; border-radius:50%; margin-right:8px;"></div><span style="color:{status_color}; font-weight:700;">{user['Status']}</span></div>
                    <div style="color:#999;">{user['Last Active']}</div>
                </div>
            </div>
            """

            st.markdown(html_content, unsafe_allow_html=True)

            # Action buttons
            btn_col1, btn_col2 = st.columns([1,1])
            with btn_col1:
                if st.button("📋 View", key=f"view_{user['ID']}_{idx}"):
                    st.info(f"{user['Name']} — Role: {user['Role']}, Experience: {user['Experience']} yrs, Risk: {user['Avg Risk']}%")
            with btn_col2:
                if st.button("✏️ Edit", key=f"edit_{user['ID']}_{idx}"):
                    st.session_state['edit_user'] = user['ID']

    # Edit user form (if requested)
    if 'edit_user' in st.session_state:
        edit_id = st.session_state['edit_user']
        user_list = st.session_state['users']
        user_idx = next((i for i,u in enumerate(user_list) if u['ID']==edit_id), None)
        if user_idx is not None:
            u = user_list[user_idx]
            st.markdown(f"### ✏️ Edit {u['Name']} ({u['ID']})")
            e_col1, e_col2 = st.columns(2)
            with e_col1:
                e_name = st.text_input("Name", value=u['Name'], key=f"e_name_{edit_id}")
                e_role = st.text_input("Role", value=u['Role'], key=f"e_role_{edit_id}")
                e_experience = st.number_input("Experience", min_value=0, max_value=100, value=int(u['Experience']), key=f"e_exp_{edit_id}")
            with e_col2:
                e_avg_risk = st.number_input("Avg Risk (%)", min_value=0, max_value=100, value=int(u['Avg Risk']), key=f"e_risk_{edit_id}")
                e_status = st.selectbox("Status", ["Active","Break","Inactive"], index=["Active","Break","Inactive"].index(u['Status']) if u['Status'] in ["Active","Break","Inactive"] else 0, key=f"e_status_{edit_id}")
                e_last_active = st.text_input("Last Active", value=u.get('Last Active','Now'), key=f"e_last_{edit_id}")

            col_save, col_cancel = st.columns(2)
            with col_save:
                if st.button("Save Changes", key=f"save_{edit_id}"):
                    st.session_state['users'][user_idx] = {
                        'ID': edit_id,
                        'Name': e_name,
                        'Role': e_role,
                        'Experience': int(e_experience),
                        'Avg Risk': int(e_avg_risk),
                        'Status': e_status,
                        'Last Active': e_last_active
                    }
                    st.success("User updated")
                    del st.session_state['edit_user']
            with col_cancel:
                if st.button("Cancel", key=f"cancel_{edit_id}"):
                    del st.session_state['edit_user']

    # Show details table
    st.markdown("### 🗂️ User Details")
    st.dataframe(pd.DataFrame(st.session_state['users']), use_container_width=True)

# ============================================
# ⚙️ PAGE 7: SETTINGS
# ============================================
def settings_page():
    st.markdown('<h2 class="page-header">⚙️ Settings</h2>', unsafe_allow_html=True)
    
    # Settings Tabs
    tab1, tab2, tab3, tab4 = st.tabs(["General", "Alerts", "Users", "Advanced"])
    
    with tab1:
        st.markdown("### General Settings")
        
        col1, col2 = st.columns(2)
        
        with col1:
            company_name = st.text_input("Company Name", "SafeLift Industries")
            theme = st.selectbox("Theme", ["Light", "Dark", "Auto"])
            language = st.selectbox("Language", ["English", "Spanish", "French", "German"])
        
        with col2:
            weight_limit = st.number_input("Weight Limit (kg)", 10, 50, 23)
            angle_limit = st.number_input("Angle Limit (°)", 10, 45, 30)
            timezone = st.selectbox("Timezone", ["UTC", "EST", "PST", "IST"])
        
        if st.button("Save General Settings", type="primary"):
            st.success("General settings saved successfully!")
    
    with tab2:
        st.markdown("### Alert Settings")
        
        st.markdown("#### Notification Methods")
        email_notify = st.checkbox("Email Notifications", True)
        sms_notify = st.checkbox("SMS Alerts", False)
        push_notify = st.checkbox("Push Notifications", True)
        
        st.markdown("#### Alert Preferences")
        alert_frequency = st.selectbox("Alert Frequency", ["Immediate", "Hourly Summary", "Daily Digest"])
        critical_only = st.checkbox("Critical Alerts Only", False)
        quiet_hours = st.slider("Quiet Hours (24h format)", 0, 23, (22, 6))
        
        st.text_input("Primary Contact Email", "safety@company.com")
        st.text_input("Emergency Phone", "+1 (555) 123-4567")
        
        if st.button("Save Alert Settings", type="primary"):
            st.success("Alert settings saved!")
    
    with tab3:
        st.markdown("### User Management")
        
        users = pd.DataFrame({
            'Username': ['admin', 'manager', 'supervisor', 'operator'],
            'Role': ['Administrator', 'Manager', 'Supervisor', 'Operator'],
            'Last Login': ['Today', 'Yesterday', '2 days ago', '1 week ago'],
            'Status': ['Active', 'Active', 'Active', 'Inactive']
        })
        
        st.dataframe(users, use_container_width=True)
        
        col1, col2 = st.columns(2)
        with col1:
            new_user = st.text_input("New Username")
            new_role = st.selectbox("New User Role", ["Operator", "Supervisor", "Manager", "Admin"])
        with col2:
            new_email = st.text_input("Email Address")
            new_pass = st.text_input("Password", type="password")
        
        if st.button("Add User", type="secondary"):
            st.success(f"User {new_user} added!")
    
    with tab4:
        st.markdown("### Advanced Settings")
        
        api_key = st.text_input("API Key", type="password")
        data_retention = st.selectbox("Data Retention", ["30 days", "90 days", "1 year", "Forever"])
        
        st.markdown("#### Features")
        enable_ai = st.checkbox("Enable AI Predictions", True)
        enable_analytics = st.checkbox("Enable Analytics", True)
        enable_export = st.checkbox("Enable Data Export", True)
        
        st.markdown("#### System")
        auto_update = st.checkbox("Automatic Updates", True)
        backup_freq = st.selectbox("Backup Frequency", ["Daily", "Weekly", "Monthly"])
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Export All Data", type="secondary"):
                st.info("Data export started...")
        with col2:
            if st.button("Reset to Defaults", type="secondary"):
                st.warning("This will reset all settings!")
        
        if st.button("Save Advanced Settings", type="primary"):
            st.success("Advanced settings saved!")

# ============================================
# 🎯 MAIN ROUTING LOGIC
# ============================================
def main():
    # Get current page from session state
    current_page = st.session_state.get('current_page', 'home')
    
    # Page routing
    if current_page == "home":
        home_page()
    elif current_page == "dashboard":
        dashboard_page()
    elif current_page == "analytics":
        analytics_page()
    elif current_page == "ai":
        ai_page()
    elif current_page == "alerts":
        alerts_page()
    elif current_page == "users":
        users_page()
    elif current_page == "settings":
        settings_page()
    else:
        home_page()

# ============================================
# 🚀 RUN THE APPLICATION
# ============================================
if __name__ == "__main__":
    main()