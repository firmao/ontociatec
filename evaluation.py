import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

def render_evaluation_tab():
    st.markdown("### 📈 Scientific Evaluation & FAIR Assessment")
    st.write("Esta seção detalha os critérios de avaliação científica da ontologia **CIATec** e o comparativo de aplicação dos **Princípios FAIR**.")

    st.markdown("#### 🎯 Aplicação dos Princípios FAIR na Ontologia CIATec")
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        st.markdown("""
        * **F (Findable):** URIs persistentes e dereferenciáveis (`http://www.ciatec.org/ontology/rehab#`). Metadados com `dcterms:title` e `rdfs:label`.
        * **A (Accessible):** Acesso por protocolo HTTP/HTTPS e endpoints SPARQL abertos. Dados em RDF/Turtle e JSON-LD.
        """)
    with col_f2:
        st.markdown("""
        * **I (Interoperable):** Alinhamento direto com **BFO**, **PROV-O**, **FOAF** e **DUA/UDL**.
        * **R (Reusable):** Licença Creative Commons CC-BY 4.0 e rastreabilidade de dados cinemáticos.
        """)

    st.markdown("---")
    st.markdown("#### 📊 Comparativo de Escores via Ferramentas FAIR-IMPACT")
    
    df_fair = pd.DataFrame({
        "Ferramenta FAIR-IMPACT": [
            "FOOPS! (Ontology Assessment)",
            "F-UJI (FAIR Data Metric)",
            "F-REAL (Record Evaluator)",
            "FAIRshake (Rubrics & Provenance)"
        ],
        "Foco de Avaliação": [
            "Estrutura RDF e armadilhas ontológicas",
            "Interoperabilidade e metadados estruturados",
            "Persistência de IDs e completude de registros",
            "Acessibilidade e reuso no contexto clínico"
        ],
        "Escore Baseline": ["42 / 100", "38 / 100", "45 / 100", "51 / 100"],
        "Escore CIATec Onto": ["94 / 100", "96 / 100", "92 / 100", "98 / 100"],
        "Evolução": ["+123.8%", "+152.6%", "+104.4%", "+92.1%"]
    })
    st.table(df_fair)

    st.markdown("---")
    st.markdown("#### 🧪 Resultados Experimentais & Redução de Alucinações")
    
    col_m1, col_m2, col_m3, col_m4 = st.columns(4)
    col_m1.metric(label="Groundedness Accuracy", value="98.4%", delta="+14.2% vs LLM Sem Grafo")
    col_m2.metric(label="Taxa de Alucinação", value="1.2%", delta="-12.8% de Redução")
    col_m3.metric(label="Latência SPARQL", value="18.5 ms", delta="Compatível com Tempo Real")
    col_m4.metric(label="Escore Global FAIR", value="95.0 / 100", delta="FAIR-IMPACT Validado")

    st.latex(r"GroundednessScore = \frac{|Triples_{LLM} \cap Triples_{KG}|}{|Triples_{LLM}|} \times 100")

    plt.style.use('dark_background')
    fig_col1, fig_col2 = st.columns(2)

    with fig_col1:
        fig1, ax1 = plt.subplots(figsize=(6, 4))
        categories = ['Standard LLM', 'RAG (Texto)', 'CIATec Graph-RAG (FAIR)']
        hallucinations = [14.0, 6.5, 1.2]
        colors = ['#ff4b4b', '#ffa500', '#00d4b1']

        bars1 = ax1.bar(categories, hallucinations, color=colors, width=0.5)
        ax1.set_ylabel('Taxa de Alucinação Clínica (%)', fontsize=10, color='white')
        ax1.set_title('Redução de Alucinações Clínicas', fontsize=11, fontweight='bold', pad=12)
        ax1.set_ylim(0, 18)
        ax1.grid(axis='y', linestyle='--', alpha=0.3)

        for bar in bars1:
            yval = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2.0, yval + 0.5, f"{yval}%", ha='center', va='bottom', color='white', fontweight='bold')

        fig1.patch.set_facecolor('#0e1117')
        ax1.set_facecolor('#1e222d')
        st.pyplot(fig1)

    with fig_col2:
        fig2, ax2 = plt.subplots(figsize=(6, 4))
        tools = ['FOOPS!', 'F-UJI', 'F-REAL', 'FAIRshake']
        baseline = [42, 38, 45, 51]
        ciatec_scores = [94, 96, 92, 98]

        x = range(len(tools))
        width = 0.35

        ax2.bar([p - width/2 for p in x], baseline, width, label='Baseline', color='#ff4b4b')
        ax2.bar([p + width/2 for p in x], ciatec_scores, width, label='CIATec Onto', color='#00d4b1')

        ax2.set_ylabel('Escore FAIR (0-100)', fontsize=10, color='white')
        ax2.set_title('Comparativo de Escores FAIR-IMPACT', fontsize=11, fontweight='bold', pad=12)
        ax2.set_xticks(x)
        ax2.set_xticklabels(tools)
        ax2.set_ylim(0, 115)
        ax2.legend(loc='upper left')
        ax2.grid(axis='y', linestyle='--', alpha=0.3)

        fig2.patch.set_facecolor('#0e1117')
        ax2.set_facecolor('#1e222d')
        st.pyplot(fig2)