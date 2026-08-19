import streamlit as st
import streamlit.components.v1 as components
from ontology import build_ciatec_ontology, render_pyvis_graph
from evaluation import render_evaluation_tab
from llm_helper import load_local_llm, generate_llm_response

def render_stage_1():
    st.markdown("<span class='level-badge'>FASE 1 DE 4</span>", unsafe_allow_html=True)
    st.subheader("🎯 Definindo os Vocabulários e Ontologias FAIR")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Vocabulários Padrão Propostos:")
        v1 = st.checkbox("BFO / OBO Foundry", value=True)
        v2 = st.checkbox("PROV-O (W3C Provenance Ontology)", value=True)
        v3 = st.checkbox("FOAF / Schema.org", value=True)
        v4 = st.checkbox("DUA / UDL", value=True)
    
    with col2:
        st.info("💡 **FAIR:** Garante a interoperabilidade entre exames clínicos, sensores cinemáticos e jogos sérios.")
    
    if st.button("Avançar para Fase 2 ➡️"):
        st.session_state.ontology_config["vocabularies"] = [v for v, sel in [("BFO", v1), ("PROV-O", v2), ("FOAF", v3), ("DUA", v4)] if sel]
        st.session_state.score = 25
        st.session_state.stage = 2
        st.rerun()

def render_stage_2():
    st.markdown("<span class='level-badge'>FASE 2 DE 4</span>", unsafe_allow_html=True)
    st.subheader("🏀 Os Três Domínios do Framework de Gameplay CIATec")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("#### Participant Domain")
        p1 = st.checkbox("GMFCS/MACS", value=True)
        p2 = st.checkbox("Idade/Sexo", value=True)
    with col2:
        st.markdown("#### Performance Domain")
        f1 = st.checkbox("Practice Exposure", value=True)
        f2 = st.checkbox("Ball-Holding Time", value=True)
    with col3:
        st.markdown("#### Game-Related Domain")
        g1 = st.checkbox("Velocidade do Oponente", value=True)
        g2 = st.checkbox("Posição do Arremesso", value=True)

    if st.button("Avançar para Fase 3 ➡️"):
        st.session_state.score = 50
        st.session_state.stage = 3
        st.rerun()

def render_stage_3():
    st.markdown("<span class='level-badge'>FASE 3 DE 4</span>", unsafe_allow_html=True)
    st.subheader("🤖 Sensorimotor Physical-Digital Twin & Estrutura Multimodal")
    
    dt_l1 = st.checkbox("Nível Basal: Dados Clínicos", value=True)
    dt_l2 = st.checkbox("Nível Sessão: Data e Dispositivo", value=True)
    dt_l3 = st.checkbox("Nível Tentativa: Sensores Cinemáticos", value=True)
    dt_l4 = st.checkbox("Nível Evento: Colisão/Toque", value=True)
    
    rag_option = st.radio("Estratégia LLM:", ["Graph-RAG com Validação Ontológica", "Relatórios Preditivos com SPARQL", "Adaptação de Dificuldade em Tempo Real"])
    
    if st.button("Finalizar Configuração 🚀"):
        st.session_state.ontology_config["llm_strategy"] = rag_option
        st.session_state.score = 100
        st.session_state.stage = 4
        st.rerun()

def render_stage_4():
    st.markdown("<span class='level-badge'>FASE 4 DE 4 - CONCLUÍDO</span>", unsafe_allow_html=True)
    st.balloons()
    st.subheader("🎉 Ontologia FAIR, Avaliação Científica e Integração LLM Geradas com Sucesso!")
    
    g = build_ciatec_ontology()
    
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📄 Ontologia RDF/Turtle (FAIR)", 
        "🧠 Prompt & Contexto LLM (Graph-RAG)", 
        "📊 Resumo da PoC",
        "📈 Performance & Evaluation",
        "💬 Assistente LLM Gratuito"
    ])
    
    with tab1:
        st.markdown("### Ontologia OWL/RDF Serializada em Turtle (`.ttl`)")
        turtle_data = g.serialize(format="turtle")
        st.code(turtle_data, language="ttl")
        st.download_button("💾 Baixar Arquivo .ttl", turtle_data, "ciatec_fair_ontology.ttl", "text/turtle")
        
    with tab2:
        st.markdown("### System Prompt / Contexto Graph-RAG")
        st.code(f"SYSTEM PROMPT CIATec\nEstratégia: {st.session_state.ontology_config['llm_strategy']}\nContexto: Grounded via SPARQL", language="markdown")
        
    with tab3:
        st.markdown("### 📊 Relatório da PoC")
        st.json(st.session_state.ontology_config)
        
    with tab4:
        render_evaluation_tab()
        
    with tab5:
        st.markdown("### 💬 Assistente Virtual CIATec (LLM Local Offline)")
        llm_pipeline = load_local_llm()
        
        for msg in st.session_state.chat_history:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        if user_query := st.chat_input("Pergunte algo sobre os dados ontológicos:"):
            st.session_state.chat_history.append({"role": "user", "content": user_query})
            with st.chat_message("user"):
                st.markdown(user_query)

            if llm_pipeline:
                with st.chat_message("assistant"):
                    with st.spinner("Gerando resposta local..."):
                        rdf_text = g.serialize(format="turtle")
                        response = generate_llm_response(llm_pipeline, rdf_text, user_query)
                        st.markdown(response)
                        st.session_state.chat_history.append({"role": "assistant", "content": response})
            else:
                st.error("O modelo LLM local não foi carregado corretamente.")

    st.markdown("---")
    st.subheader("🌐 Visualização Interativa da Ontologia")
    graph_html = render_pyvis_graph(g)
    components.html(graph_html, height=580, scrolling=False)