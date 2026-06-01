import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta, date
import pandas as pd
import sys
import os
from numpy import select

# Add root to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from ui.utils.data_handler import (
    load_meter_data,
    load_meter_settings,
    get_hourly_usage_today,
    get_daily_units_trend,
    calculate_daily_stats,
    calculate_peak_units_today,
    calculate_normal_units_today,
)

# Page config
st.set_page_config(
    page_title="Smart Meter - Dashboard",
    page_icon="📊",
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

# Welcome section
st.markdown("""
    <div style="background: linear-gradient(135deg, #0ea5e9 0%, #60a5fa 100%); 
                color: white; 
                padding: 2rem; 
                border-radius: 1rem; 
                margin: 2rem 0;
                box-shadow: 0 4px 6px rgba(30, 58, 138, 0.15);">
        <h2 style="margin-top: 0;">Welcome to Your Energy Dashboard 👋</h2>
        <p style="font-size: 1.1rem; margin: 1rem 0; opacity: 0.95;">
            Monitor your electricity consumption in real-time, track your monthly targets, 
            and make informed decisions about your energy usage.
        </p>
    </div>
""", unsafe_allow_html=True)


@st.fragment(run_every=0.5)
def sync_dashboard():

    settings = load_meter_settings()
    stats = calculate_daily_stats()
    hourly_data = get_hourly_usage_today()
    daily_trend = get_daily_units_trend(days=7)

    # ============= TOP 4 METRIC CARDS =============
    st.markdown('<h3 class="section-title">Today\'s Summary</h3>', unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Today Total Units</div>
                <div class="metric-value">{stats['today_units']:.2f}</div>
                <div class="metric-unit">kWh</div>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">This Month Units</div>
                <div class="metric-value">{stats['month_units']:.2f}</div>
                <div class="metric-unit">kWh</div>
            </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Today's Bill</div>
                <div class="metric-value">Rs {stats['today_bill']:.2f}</div>
                <div class="metric-unit">PKR</div>
            </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">This Month's Bill</div>
                <div class="metric-value">Rs {stats['month_bill']:.2f}</div>
                <div class="metric-unit">PKR</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # ============= MONTHLY TARGETS SECTION =============
    st.markdown('<h3 class="section-title">Monthly Targets & Tracking</h3>', unsafe_allow_html=True)

    monthly_target = settings.get('monthly_target', 500)
    monthly_used = stats['month_units']
    monthly_remaining = max(0, monthly_target - monthly_used)
    monthly_percentage = min(100, (monthly_used / monthly_target * 100) if monthly_target > 0 else 0)

    # Calculate daily target status
    # days_in_month = 30
    # expected_daily = monthly_target / days_in_month

    daily_preset = settings.get('daily_preset', 10)
    today_units = stats['today_units']
    daily_status = "Saved" if today_units <= daily_preset else "Exceeded"
    daily_difference = today_units - daily_preset if today_units > daily_preset else 0
    today_remaining = max(0, daily_preset - today_units)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
            <div class="info-box">
                <div class="info-box-title">Monthly Target</div>
                <div class="info-box-value">{monthly_target} kWh</div>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
            <div class="info-box">
                <div class="info-box-title">Monthly Remaining</div>
                <div class="info-box-value">{monthly_remaining:.2f} kWh</div>
            </div>
        """, unsafe_allow_html=True)

    with col3:
        status_class = "status-saved" if daily_status == "Saved" else "status-danger"
        st.markdown(f"""
            <div class="info-box">
                <div class="info-box-title">Daily Target Status</div>
                <div class="{status_class}">{daily_status} {today_remaining:.2f} kWh</div>
            </div>
        """, unsafe_allow_html=True)

    # Ring chart for monthly progress
    col1, col2 = st.columns([1.5, 1])

    with col1:
        st.markdown("**Monthly Usage Progress**")
        fig_ring = go.Figure(data=[go.Pie(
            labels=['Used', 'Remaining'],
            values=[monthly_used, monthly_remaining],
            hole=0.6,
            marker=dict(colors=['#0ea5e9', '#e2e8f0']),
            textinfo='label+percent',
            textposition='auto',
            hovertemplate='<b>%{label}</b><br>%{value:.2f} kWh<br>%{percent}<extra></extra>'
        )])
        fig_ring.update_layout(
            height=300,
            showlegend=True,
            margin=dict(l=10, r=10, t=30, b=10)
        )
        st.plotly_chart(fig_ring, use_container_width=True)

    with col2:
        st.markdown("**Daily Target Comparison**")
        fig_daily = go.Figure(data=[go.Pie(
            labels=['Today Used', 'Remaining to Target'],
            values=[today_units, today_remaining],
            hole=0.6,
            marker=dict(colors=['#ef4444' if daily_status == "Exceeded" else '#10b981', '#e2e8f0']),
            textinfo='label+percent',
            textposition='auto',
            hovertemplate='<b>%{label}</b><br>%{value:.2f} kWh<br>%{percent}<extra></extra>'
        )])
        fig_daily.update_layout(
            height=300,
            showlegend=True,
            margin=dict(l=10, r=10, t=30, b=10)
        )
        st.plotly_chart(fig_daily, use_container_width=True)

    st.markdown("---")

    # ============= GRAPHS SECTION =============
    st.markdown('<h3 class="section-title">Usage Analytics</h3><br>', unsafe_allow_html=True)

    # Date range selector for daily trends
    col1, col2, _ , _ = st.columns([1,1,3,4], gap='xxsmall', vertical_alignment='center')

    if 'days_selected' not in st.session_state:
        st.session_state.days_selected = 7

    with col1:
        if st.button("Last 7 Days"):
            st.session_state.days_selected = 7

    with col2:
        if st.button("Last 30 Days"):
            st.session_state.days_selected = 30


    # Daily usage trend
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Daily Usage Trend**")
        days_selected = st.session_state.get('days_selected', 7)
        daily_trend = get_daily_units_trend(days=days_selected)
        
        if not daily_trend.empty:
            fig_daily_trend = go.Figure()
            fig_daily_trend.add_trace(go.Scatter(
                x=daily_trend['date_str'],
                y=daily_trend['daily_units'],
                mode='lines+markers',
                name='Daily Units',
                line=dict(color='#0ea5e9', width=3),
                marker=dict(size=8),
                fill='tozeroy',
                fillcolor='rgba(14, 165, 233, 0.2)',
                hovertemplate='<b>%{x}</b><br>%{y:.2f} kWh<extra></extra>'
            ))
            fig_daily_trend.update_layout(
                height=350,
                xaxis_title="Date",
                yaxis_title="Units Consumed (kWh)",
                template="plotly_white",
                hovermode='x unified',
                margin=dict(l=50, r=20, t=20, b=50)
            )
            st.plotly_chart(fig_daily_trend, use_container_width=True)
        else:
            st.info("No daily trend data available")

    # Hourly usage breakdown
    with col2:
            
        st.markdown("**Hourly Usage Today**")

        if not hourly_data.empty:
            # Define the conditions
            conditions = [
                (hourly_data['is_max'] == True),           # Priority 1: Max value
                (hourly_data['peak'] == False),            # Priority 2: Not a peak
                (hourly_data['peak'] == True)              # Priority 3: Is a peak
            ]

            # Define the corresponding colors
            choices = [
                '#ef4444',  # Red (for is_max)
                '#3b82f6',  # Blue (for peak == False)
                '#10b981'   # Green (for peak == True)
            ]

            # Apply the logic
            hourly_data['colors'] = select(conditions, choices, default='#3b82f6')

            # If you specifically need a list for a plotting library (like Matplotlib/Plotly)
            colors = hourly_data['colors'].tolist()
            
            fig_hourly = go.Figure()
            fig_hourly.add_trace(go.Bar(
                x=hourly_data['hour'].astype(str) + ':00',
                y=hourly_data['hourly_units'],
                marker=dict(color=colors),
                text=hourly_data['hourly_units'].round(2),
                textposition='outside',
                hovertemplate='<b>%{x}</b><br>Units: %{y:.2f} kWh<extra></extra>'
            ))
            
            fig_hourly.update_layout(
                height=350,
                xaxis_title="Hour of Day",
                yaxis_title="",
                template="plotly_white",
                showlegend=False,
                margin=dict(l=50, r=20, t=60, b=50)
            )
            
            st.plotly_chart(fig_hourly, use_container_width=True)
            
            # Legend
            st.markdown("""
                <div class="legend">
                    <div class="legend-item">
                        <div class="legend-color legend-color-blue"></div>
                        <span>Normal Hours</span>
                    </div>
                    <div class="legend-item">
                        <div class="legend-color legend-color-red"></div>
                        <span>High Usage Hours</span>
                    </div>
                    <div class="legend-item">
                        <div class="legend-color legend-color-green"></div>
                        <span>Peak Hours</span>
                    </div>
                </div>
            """, unsafe_allow_html=True)
        else:
            st.info("No hourly data available for today")

    st.markdown("---")

    # ============= BILLING DETAILS SECTION =============
    st.markdown('<h3 class="section-title">Billing Information</h3>', unsafe_allow_html=True)

    normal_units = calculate_normal_units_today()
    peak_units = calculate_peak_units_today()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Normal Units Today</div>
                <div class="metric-value">{normal_units:.2f}</div>
                <div class="metric-unit">kWh</div>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Peak Units Today</div>
                <div class="metric-value">{peak_units:.2f}</div>
                <div class="metric-unit">kWh</div>
            </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Slab Category</div>
                <div class="metric-value">{stats['current_slab']}</div>
                <div class="metric-unit">Units</div>
            </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Slab Rate</div>
                <div class="metric-value">Rs {stats['current_rate']:.2f}</div>
                <div class="metric-unit">per kWh</div>
            </div>
        """, unsafe_allow_html=True)

    # Environmental conditions
    st.markdown("---")
    st.markdown('<h3 class="section-title">Environmental Conditions</h3>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"""
            <div class="info-box">
                <div class="info-box-title">Temperature</div>
                <div class="info-box-value">{stats['temperature']:.1f}°C</div>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
            <div class="info-box">
                <div class="info-box-title">Humidity</div>
                <div class="info-box-value">{stats['humidity']:.1f}%</div>
            </div>
        """, unsafe_allow_html=True)

    # Auto-refresh info
    st.markdown("""
        <div class="info-box mt-4">
            <div class="info-box-title">Last Updated</div>
            <div style="color: #64748b;">This dashboard updates every minute with real-time meter data</div>
        </div>
    """, unsafe_allow_html=True)

sync_dashboard()