import streamlit as st
from .simulator_control import simulator_control_buttons


def render_sidebar():
    """Render the common sidebar for all pages."""
    with st.sidebar:
        st.markdown("### ⚡ Smart Meter")
        st.markdown("---")
        st.markdown("**Navigation:**")

        st.page_link("app.py", label="Home", icon="🏠")
        st.page_link("pages/Stats.py", label="Data Analysis", icon="📊")
        st.page_link("pages/Agent.py", label="Agent", icon="🤖")
        st.page_link("pages/Settings.py", label="Settings", icon="⚙️")

        st.markdown("---")
        st.markdown("**Tools:**")
        
        # Add simulator button
        simulator_control_buttons()
