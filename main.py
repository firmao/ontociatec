import streamlit as st
from app_state import setup_page, init_session_state, render_sidebar
from views import render_stage_1, render_stage_2, render_stage_3, render_stage_4

def main():
    setup_page()
    init_session_state()
    render_sidebar()

    st.title("🧩 CIATec: OntoGame & LLM Architect")
    st.caption("Construção interativa de Ontologias FAIR e integração com LLMs para Reabilitação Virtual (CIATec / HINT 2026)")

    st.markdown("""
    <div class='hypothesis-card'>
        <h4 style='color: #00d4b1; margin-top: 0;'>🧪 Hipótese Central a ser Validada (PoC)</h4>
        <p style='font-size: 1.05em; line-height: 1.5; color: #e0e0e0;'>
        <i>"A integração de dados sensoriotores multimodais em um <b>Digital Twin</b> ontológico FAIR 
        combinado com um <b>LLM via Graph-RAG</b> permite predizer o estado funcional e ajustar o jogo em tempo real sem alucinações clínicas."</i>
        </p>
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.stage == 1:
        render_stage_1()
    elif st.session_state.stage == 2:
        render_stage_2()
    elif st.session_state.stage == 3:
        render_stage_3()
    elif st.session_state.stage == 4:
        render_stage_4()

if __name__ == "__main__":
    main()