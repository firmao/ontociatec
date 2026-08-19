import streamlit as st

@st.cache_resource(show_spinner="Carregando modelo local open-source (Qwen2.5-0.5B)...")
def load_local_llm():
    try:
        from transformers import pipeline
        model_id = "Qwen/Qwen2.5-0.5B-Instruct" 
        pipe = pipeline(
            "text-generation",
            model=model_id,
            device_map="auto",
            torch_dtype="auto"
        )
        return pipe
    except Exception as e:
        st.warning(f"⚠️ Não foi possível carregar o modelo PyTorch/Transformers: {e}")
        return None

def generate_llm_response(pipe, rdf_context_text, user_query):
    messages = [
        {
            "role": "system",
            "content": (
                "Você é o assistente virtual do projeto CIATec. Responda em português de forma concisa "
                "e baseada estritamente nos dados ontológicos fornecidos a seguir.\n\n"
                f"--- CONTEXTO ONTOLÓGICO (RDF/TURTLE) ---\n{rdf_context_text}\n--------------------"
            )
        },
        {"role": "user", "content": user_query}
    ]

    outputs = pipe(
        messages,
        max_new_tokens=256,
        do_sample=True,
        temperature=0.3
    )
    return outputs[0]["generated_text"][-1]["content"]