import streamlit as st

def setup_page():
    st.set_page_config(
        page_title="CIATec - OntoGame & LLM Builder",
        page_icon="🎮",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    st.markdown("""
        <style>
        .main { background-color: #0e1117; }
        .stApp { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
        .hypothesis-card {
            background-color: #1a2332;
            border-left: 6px solid #00d4b1;
            border-radius: 8px;
            padding: 18px 22px;
            margin-top: 10px;
            margin-bottom: 25px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.3);
        }
        .level-badge {
            background-color: #ff4b4b;
            color: white;
            padding: 4px 12px;
            border-radius: 20px;
            font-weight: bold;
            font-size: 0.9em;
        }
        </style>
    """, unsafe_allow_html=True)

def init_session_state():
    if 'stage' not in st.session_state:
        st.session_state.stage = 1
    if 'score' not in st.session_state:
        st.session_state.score = 0
    if 'ontology_config' not in st.session_state:
        st.session_state.ontology_config = {
            "domain": "Cerebral Palsy Rehabilitation",
            "vocabularies": ["BFO", "PROV-O", "FOAF", "Schema.org", "DUA"],
            "domains_selected": [],
            "digital_twin_levels": [],
            "llm_strategy": "Graph-RAG with Grounding"
        }
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

def render_sidebar():
    with st.sidebar:
        st.title("🎮 CIATec Game HUD")
        st.markdown("---")
        st.markdown(f"**Pontuação FAIR:** `{st.session_state.score} XP`")
        st.progress(st.session_state.score / 100)
        
        st.markdown("### 🏆 Status da Missão")
        stages_labels = [
            "1. Domínio & Vocabulários FAIR",
            "2. Os 3 Domínios do CIATec",
            "3. Digital Twin Sensorimotor",
            "4. Geração, Avaliação & LLM"
        ]
        for i, label in enumerate(stages_labels, 1):
            if i < st.session_state.stage:
                st.markdown(f"✅ ~~{label}~~")
            elif i == st.session_state.stage:
                st.markdown(f"👉 **{label}**")
            else:
                st.markdown(f"🔒 {label}")
                
        st.markdown("---")
        if st.button("🔄 Reiniciar Missão"):
            st.session_state.stage = 1
            st.session_state.score = 0
            st.session_state.ontology_config = {
                "domain": "Cerebral Palsy Rehabilitation",
                "vocabularies": ["BFO", "PROV-O", "FOAF", "Schema.org", "DUA"],
                "domains_selected": [],
                "digital_twin_levels": [],
                "llm_strategy": "Graph-RAG with Grounding"
            }
            st.session_state.chat_history = []
            st.rerun()