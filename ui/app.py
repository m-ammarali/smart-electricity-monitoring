import streamlit as st

def main():
    # Page config - Home page
    st.set_page_config(
        page_title="Smart Electricity Monitoring",
        page_icon="⚡",
        layout="wide"
    )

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
            <h1>⚡ Smart Electricity Monitoring System</h1>
            <p>Welcome to your intelligent electricity monitoring dashboard</p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # Features section
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
            <div class="metric-card" style="text-align: center;">
                <div style="font-size: 2.5rem; margin-bottom: 1rem;">📊</div>
                <div class="metric-label" style="text-transform: none; letter-spacing: normal;">Real-Time Analytics</div>
                <p style="color: #64748b; font-size: 0.9rem; margin-top: 0.5rem;">
                    View your hourly, daily, and monthly consumption patterns
                </p>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
            <div class="metric-card" style="text-align: center;">
                <div style="font-size: 2.5rem; margin-bottom: 1rem;">🎯</div>
                <div class="metric-label" style="text-transform: none; letter-spacing: normal;">Target Tracking</div>
                <p style="color: #64748b; font-size: 0.9rem; margin-top: 0.5rem;">
                    Monitor your daily and monthly targets with visual comparisons
                </p>
            </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
            <div class="metric-card" style="text-align: center;">
                <div style="font-size: 2.5rem; margin-bottom: 1rem;">⚙️</div>
                <div class="metric-label" style="text-transform: none; letter-spacing: normal;">Easy Configuration</div>
                <p style="color: #64748b; font-size: 0.9rem; margin-top: 0.5rem;">
                    Customize your targets and presets in the Settings page
                </p>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Getting started section
    st.markdown('<h2 style="color: #1e3a8a; border-bottom: 2px solid #0ea5e9; padding-bottom: 0.75rem;">🚀 Getting Started</h2>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
            <div class="info-box">
                <div class="info-box-title">Step 1: View Dashboard</div>
                <p style="color: #64748b; margin: 1rem 0;">
                    Navigate to the <strong>📊 Stats</strong> page to see your real-time consumption data, usage trends, 
                    and billing information. The dashboard updates every minute with the latest meter readings.
                </p>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
            <div class="info-box">
                <div class="info-box-title">Step 2: Configure Settings</div>
                <p style="color: #64748b; margin: 1rem 0;">
                    Visit the <strong>⚙️ Settings</strong> page to set your monthly consumption targets and daily presets. 
                    Choose from predefined options or create a custom target based on your needs.
                </p>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Key metrics overview
    st.markdown('<h2 style="color: #1e3a8a; border-bottom: 2px solid #0ea5e9; padding-bottom: 0.75rem;">📈 Dashboard Features</h2>', unsafe_allow_html=True)

    features = [
        {
            "title": "Today's Summary",
            "description": "Quick overview of today's consumption and billing with 4 key metrics"
        },
        {
            "title": "Monthly Targets",
            "description": "Track your monthly usage against your preset target with visual ring charts"
        },
        {
            "title": "Daily Usage Trends",
            "description": "Analyze 7-day or 30-day trends to understand your consumption patterns"
        },
        {
            "title": "Hourly Breakdown",
            "description": "Color-coded hourly consumption (Normal/High/Peak) for today's usage"
        },
        {
            "title": "Billing Information",
            "description": "Detailed breakdown of normal units, peak units, and current slab rates"
        },
        {
            "title": "Environmental Data",
            "description": "Monitor temperature and humidity that affect your energy consumption"
        }
    ]

    cols = st.columns(2)
    for idx, feature in enumerate(features):
        with cols[idx % 2]:
            st.markdown(f"""
                <div class="comparison-item">
                    <div style="font-weight: 700; color: #1e3a8a; margin-bottom: 0.5rem; font-size: 1.1rem;">
                        {feature['title']}
                    </div>
                    <div style="color: #64748b; font-size: 0.95rem;">
                        {feature['description']}
                    </div>
                </div>
            """, unsafe_allow_html=True)

    st.markdown("---")

    # Color legend explanation
    st.markdown('<h2 style="color: #1e3a8a; border-bottom: 2px solid #0ea5e9; padding-bottom: 0.75rem;">🎨 Understanding the Charts</h2>', unsafe_allow_html=True)

    st.markdown("""
        <div class="legend" style="margin: 1.5rem 0;">
            <div class="legend-item">
                <div class="legend-color legend-color-blue"></div>
                <span><strong>Normal Hours</strong> - Regular consumption periods</span>
            </div>
            <div class="legend-item">
                <div class="legend-color legend-color-red"></div>
                <span><strong>High Usage Hours</strong> - Elevated consumption periods</span>
            </div>
            <div class="legend-item">
                <div class="legend-color legend-color-green"></div>
                <span><strong>Peak Hours</strong> - Maximum consumption periods</span>
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # Tips section
    st.markdown('<h2 style="color: #1e3a8a; border-bottom: 2px solid #0ea5e9; padding-bottom: 0.75rem;">💡 Energy Saving Tips</h2>', unsafe_allow_html=True)

    tips = [
        "Monitor your peak hour consumption and try to shift non-essential activities to off-peak hours",
        "Set realistic monthly targets based on your household size and climate conditions",
        "Use the hourly breakdown to identify which times of day consume the most energy",
        "Review monthly trends to spot seasonal patterns and plan accordingly",
        "Check the environmental conditions section to understand temperature and humidity impacts"
    ]

    for idx, tip in enumerate(tips, 1):
        st.markdown(f"""
            <div class="info-box" style="margin-bottom: 0.75rem;">
                <span style="font-weight: 700; color: #0ea5e9;">💡 Tip {idx}:</span> {tip}
            </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Footer
    st.markdown("""
        <div style="text-align: center; padding: 2rem; color: #64748b; border-top: 1px solid #e2e8f0; margin-top: 2rem;">
            <p>Smart Electricity Monitoring System v1.0</p>
            <p style="font-size: 0.85rem; margin-top: 0.5rem;">Powered by Streamlit | Last updated: 2026</p>
        </div>
    """, unsafe_allow_html=True)

if __name__ == '__main__':
    main()