import streamlit as st
import sys
import os

# Add root to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from agent.agent import agent as create_agent

# Page config
st.set_page_config(
    page_title="Smart Meter - Agent",
    page_icon="🤖",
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
        <h1>🤖 Smart Electricity Agent</h1>
        <p>Ask questions about your electricity usage and get intelligent insights</p>
    </div>
""", unsafe_allow_html=True)

# Initialize agent
@st.cache_resource
def get_agent():
    return create_agent()

agent = get_agent()

# Chat interface
st.markdown('<h3 class="section-title">Ask the Agent</h3>', unsafe_allow_html=True)

user_question = st.text_input("Enter your question about electricity usage:", placeholder="e.g., Predict electricity usage for tomorrow?")

if st.button("Ask Agent"):
    if user_question:
        with st.spinner("Thinking..."):
            try:
                response = agent.invoke({"messages": [{"role": "user", "content": user_question}]})
                st.success("Agent Response:")
                msg = response['messages'][-1]
                msg_content = msg.content[0]
                st.write(msg_content['text'])
            except Exception as e:
                st.error(f"Error: {str(e)}")
    else:
        st.warning("Please enter a question.")

# Example questions
st.markdown("---")
st.markdown("**Example Questions:**")
examples = [
    "What is my current electricity usage?",
    "Predict electricity usage for next week",
    "How can I reduce my peak hour consumption?",
    "Show me trends in my daily usage"
]

for example in examples:
    if st.button(example, key=example):
        user_question = example
        st.rerun()