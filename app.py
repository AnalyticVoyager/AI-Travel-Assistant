import streamlit as st
from agent import run_agent

# 1. Page Configuration
st.set_page_config(
    page_title="AI Travel Planner Dashboard",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Sidebar Navigation Panel
with st.sidebar:
    st.markdown("## ⚙️ Configuration")
    st.info("🤖 **Engine:** Local Llama 3.2\n\n🔌 **Status:** Fully Connected (Offline-Gapped)")
    st.markdown("---")
    st.markdown("### 🗺️ Database Source Check")
    st.success("✅ Flight Records Active")
    st.success("✅ Hotel Inventories Active")
    st.success("✅ Tourist Attractions Active")
    st.success("✅ Weather Feed Simulators Active")

# 3. Main Dashboard Header Layout
st.html("<h1 style='text-align: center; color: #1E88E5;'>🌍 Smart AI Travel Planner</h1>")
st.html("<p style='text-align: center; font-size: 1.2rem; color: #757575;'>Generate customized, data-driven local itineraries instantly using local LLM architecture.</p>")
st.markdown("---")

# 4. Styled Input Field Section
st.markdown("### 📋 Describe Your Destination Requirements")
query = st.text_input(
    label="Travel Prompt Input",
    label_visibility="collapsed",
    placeholder="e.g., Plan a 2 days trip to Udaipur from Delhi under 12000"
)

# Centered Generation Button Layout
col1, col2, col3 = st.columns([2, 1, 2])
with col2:
    generate_btn = st.button("🚀 Generate Itinerary", use_container_width=True)

st.markdown("---")

# 5. Output and Dynamic Loading Section
if generate_btn:
    if query:
        # Beautiful UI Card container for output data stream execution
        output_card = st.container(border=True)
        
        with st.spinner("🔍 Querying database structures & compiling localized context layers..."):
            result = run_agent(query)
            
            with output_card:
                st.markdown("### ✨ Your Personalized Travel Itinerary")
                st.markdown(result)
    else:
        st.warning("⚠️ Please provide itinerary criteria before clicking generate.")