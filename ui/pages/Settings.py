import streamlit as st
import sys
import os

# Add root to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from ui.utils.data_handler import load_meter_settings, save_meter_settings

# Page config
st.set_page_config(
    page_title="Smart Meter - Settings",
    page_icon="⚙️",
    layout="wide"
)

# Initialize session state
if 'monthly_preset' not in st.session_state:
    current_settings = load_meter_settings()
    st.session_state.monthly_preset = current_settings.get('monthly_preset', 'Medium 400')
    st.session_state.daily_preset = current_settings.get('daily_preset', 'Medium 10 kWh')
    st.session_state.monthly_target = current_settings.get('monthly_target', 200)
    st.session_state.daily_preset_value = current_settings.get('daily_preset', 10)

with st.sidebar:

    st.markdown("### ⚡ Smart Meter")
    st.markdown("---")
    st.markdown("**Navigation:**")

    st.page_link("app.py", label="Home", icon="🏠")
    st.page_link("pages/Stats.py", label="Data Analysis", icon="📊")
    st.page_link("pages/Agent.py", label="Agent", icon="🤖")
    st.page_link("pages/Settings.py", label="Settings", icon="⚙️")

    
# Load CSS
with open("assets/style.css", "r") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Header
st.markdown("""
    <div class="header">
        <h1>⚙️ Meter Settings</h1>
        <p>Configure your electricity meter preferences and targets</p>
    </div>
""", unsafe_allow_html=True)

# Settings form
st.markdown('<h3 class="section-title">Configuration</h3>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Monthly Target Configuration**")
    
    monthly_preset = st.selectbox(
        "Select Monthly Preset",
        options=[
            "Low 200",
            "Medium 400",
            "Standard 600",
            "High 800",
            "Custom"
        ],
        key="monthly_preset_select",
        help="Choose a preset or select Custom to enter your own target"
    )
    
    # Define preset values
    preset_mapping = {
        "Low 200": 200,
        "Medium 400": 400,
        "Standard 600": 600,
        "High 800": 800,
    }
    
    if monthly_preset == "Custom":
        monthly_target = st.number_input(
            "Monthly Target (kWh)",
            min_value=50,
            max_value=2000,
            value=int(st.session_state.get('monthly_target', 400)),
            step=10,
            key="monthly_target_input",
            help="Set your desired monthly electricity consumption target"
        )
    else:
        monthly_target = preset_mapping.get(monthly_preset, 200)
        st.info(f"**Preset Target:** {monthly_target} kWh per month")

with col2:
    st.markdown("**Daily Usage Preset**")
    
    daily_preset = st.selectbox(
        "Select Daily Preset",
        options=[
            "Low 5 kWh",
            "Medium 10 kWh",
            "High 15 kWh",
            "Very High 20 kWh",
            "Custom"
        ],
        key="daily_preset_select",
        help="Daily consumption limit for alerts and recommendations"
    )
    
    # Define daily preset values
    daily_preset_mapping = {
        "Low 5 kWh": 5,
        "Medium 10 kWh": 10,
        "High 15 kWh": 15,
        "Very High 20 kWh": 20,
    }
    
    if daily_preset == "Custom":
        daily_preset_value = st.number_input(
            "Daily Preset (kWh)",
            min_value=1,
            max_value=100,
            value=int(st.session_state.get('daily_preset_value', 10)),
            step=1,
            key="daily_preset_input",
            help="Daily consumption target for tracking"
        )
    else:
        daily_preset_value = daily_preset_mapping.get(daily_preset, 10)
        st.info(f"**Preset Value:** {daily_preset_value} kWh per day")

# Save button (outside form for better reactivity)
st.markdown("---")
col_btn1, col_btn2 = st.columns([1, 4])

with col_btn1:
    if st.button("💾 Save Settings", use_container_width=True, type="primary"):
        # Prepare settings to save
        new_settings = {
            "monthly_preset": monthly_preset,
            "monthly_target": int(monthly_target),
            "daily_preset": daily_preset,
            "daily_preset_value": int(daily_preset_value)
        }
        
        # Save settings
        save_meter_settings(new_settings)
        
        # Update session state
        st.session_state.monthly_preset = monthly_preset
        st.session_state.monthly_target = int(monthly_target)
        st.session_state.daily_preset = daily_preset
        st.session_state.daily_preset_value = int(daily_preset_value)
        
        # Show success message
        st.success("✅ Settings saved successfully!")
        st.balloons()

st.markdown("---")

# Display current settings summary
st.markdown('<h3 class="section-title">Current Settings Summary</h3>', unsafe_allow_html=True)

settings = load_meter_settings()

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
        <div class="info-box">
            <div class="info-box-title">Monthly Preset</div>
            <div class="info-box-value" style="font-size: 1.25rem;">{settings.get('monthly_preset', 'N/A')}</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="info-box">
            <div class="info-box-title">Monthly Target</div>
            <div class="info-box-value">{settings.get('monthly_target', 0)} kWh</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="info-box">
            <div class="info-box-title">Daily Preset</div>
            <div class="info-box-value">{settings.get('daily_preset', 0)} kWh</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Information section
st.markdown('<h3 class="section-title">💡 How to Use</h3>', unsafe_allow_html=True)

st.markdown("""
    <div class="info-box">
        <div class="info-box-title">Understanding Presets</div>
        <ul>
            <li><strong>Monthly Preset:</strong> Choose from predefined targets or set a custom monthly electricity consumption goal</li>
            <li><strong>Daily Preset:</strong> Set a daily limit to help you track and manage daily usage more effectively</li>
        </ul>
    </div>
""", unsafe_allow_html=True)

st.markdown("""
    <div class="info-box">
        <div class="info-box-title">Preset Options</div>
        <ul>
            <li><strong>Low:</strong> For minimal consumption (200 kWh/month, 5 kWh/day)</li>
            <li><strong>Medium:</strong> For moderate consumption (400 kWh/month, 10 kWh/day)</li>
            <li><strong>Standard:</strong> For typical consumption (600 kWh/month)</li>
            <li><strong>High:</strong> For high consumption (800 kWh/month, 15-20 kWh/day)</li>
            <li><strong>Custom:</strong> Set your own specific targets</li>
        </ul>
    </div>
""", unsafe_allow_html=True)

st.markdown("""
    <div class="info-box">
        <div class="info-box-title">✨ Tips for Energy Efficiency</div>
        <ul>
            <li>Monitor daily usage trends to identify consumption patterns</li>
            <li>Peak hours typically occur in the evening (check your hourly breakdown)</li>
            <li>Set realistic targets based on your household size and appliances</li>
            <li>Use the dashboard to track progress towards your monthly goal</li>
        </ul>
    </div>
""", unsafe_allow_html=True)
