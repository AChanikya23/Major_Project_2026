import streamlit as st
import time
from agents import Researcher, Evaluator, Synthesizer

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Nexus AI Team",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CSS STYLING ---
st.markdown("""
    <style>
    /* Main Background */
    .stApp {
        background-color: #0e1117;
    }
    
    /* Gradient Text for Title */
    .gradient-text {
        background: -webkit-linear-gradient(45deg, #FF4B4B, #FF914D);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: bold;
        font-size: 3em;
        padding-bottom: 20px;
    }
    
    /* Chat Message Customization */
    .stChatMessage {
        background-color: #262730;
        border-radius: 15px;
        padding: 10px;
        margin-bottom: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR DASHBOARD ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/4712/4712009.png", width=50)
    st.title("🧩 Nexus Control")
    st.markdown("---")
    
    # Session Controls
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    
    st.markdown("### 🤖 Active Agents")
    st.success("✅ Researcher Online")
    st.warning("✅ Evaluator Online")
    st.info("✅ Synthesizer Online")
    
    st.markdown("---")
    st.caption("Powered by Llama 3.2 (Local)")

# --- MAIN INTERFACE ---
st.markdown('<div class="gradient-text">Nexus AI Research Team</div>', unsafe_allow_html=True)
st.markdown("##### 🚀 Your autonomous workforce for deep research and analysis.")

# 1. Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# 2. Display Previous Messages
for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar="👤" if message["role"] == "user" else "🤖"):
        st.markdown(message["content"])

# 3. Chat Input & Processing
if prompt := st.chat_input("Command your agent team..."):
    # Add User Message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    # 4. Agent Execution Loop
    with st.chat_message("assistant", avatar="🤖"):
        
        # Format history
        history_text = "\n".join([f"{msg['role'].upper()}: {msg['content']}" for msg in st.session_state.messages[-5:]])

        # --- AGENT 1: RESEARCHER ---
        # We use st.spinner instead of st.status to allow nested expanders
        with st.spinner("🔍 Phase 1: Researcher is gathering intelligence..."):
            research_start = time.time()
            research_result = Researcher.execute(prompt, context=history_text)
            
        # Show Result Card
        st.markdown(f"**✅ Phase 1 Complete** ({round(time.time() - research_start, 2)}s)")
        with st.expander("📄 View Raw Research Data", expanded=False):
            st.info(research_result)
            
        # --- AGENT 2: EVALUATOR ---
        with st.spinner("⚖️ Phase 2: Evaluator is critiquing logic..."):
            critique = Evaluator.execute(prompt, context=f"Research: {research_result}\nHistory: {history_text}")
        
        # Show Result Card
        st.markdown("**✅ Phase 2 Complete**")
        with st.expander("🧐 View Critique & Logic", expanded=False):
            st.warning(critique)

        # --- AGENT 3: SYNTHESIZER ---
        with st.spinner("✍️ Phase 3: Synthesizer is writing final report..."):
            final_context = f"Research: {research_result}\nCritique: {critique}\nHistory: {history_text}"
            final_response = Synthesizer.execute(prompt, context=final_context)

        # 5. Final Output Display
        st.divider()
        st.markdown("### 📝 Final Report")
        st.markdown(final_response)
        
        # Add Assistant Response to History
        st.session_state.messages.append({"role": "assistant", "content": final_response})