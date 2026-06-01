import streamlit as st
import subprocess
import sys
import os
from pathlib import Path


def start_simulator():
    """Start the meter simulator in background."""
    try:
        # Get the project root (2 levels up from ui/utils/)
        project_root = Path(__file__).resolve().parents[2]
        simulator_script = project_root / "simulator.py"
        
        if not simulator_script.exists():
            return False
        
        # Start the process in background
        process = subprocess.Popen(
            [sys.executable, str(simulator_script)],
            cwd=str(project_root),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=subprocess.CREATE_NEW_PROCESS_GROUP if sys.platform == 'win32' else 0
        )
        
        # Store process object in session state
        st.session_state.simulator_process = process
        st.session_state.simulator_pid = process.pid
        return True
    except Exception as e:
        return False


def stop_simulator():
    """Stop the running simulator."""
    if hasattr(st.session_state, 'simulator_process') and st.session_state.simulator_process:
        try:
            process = st.session_state.simulator_process
            if process.poll() is None:  # Check if process is still running
                process.terminate()
                process.wait(timeout=3)
            st.session_state.simulator_process = None
            st.session_state.simulator_pid = None
            return True
        except Exception as e:
            st.session_state.simulator_process = None
            st.session_state.simulator_pid = None
            return False
    return False


def simulator_control_buttons():
    """Display simple start/stop buttons for simulator."""
    
    # Initialize session state
    if 'simulator_process' not in st.session_state:
        st.session_state.simulator_process = None
    if 'simulator_pid' not in st.session_state:
        st.session_state.simulator_pid = None
    
    st.markdown("### Simulator Control")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("▶️ Start Simulator", use_container_width=True):
            if start_simulator():
                st.success("✅ Simulator started")
            else:
                st.error("❌ Failed to start simulator")
    
    with col2:
        if st.button("⏹️ Stop Simulator", use_container_width=True):
            if stop_simulator():
                st.success("✅ Simulator stopped")
            else:
                st.error("❌ Failed to stop simulator")
