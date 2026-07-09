import streamlit as st
from agentes import triagem, agente_financeiro, agente_tecnico

st.set_page_config(page_title="Time — Central de Atendimento", page_icon="🎧")
st.title("🎧 Time — sua central de atendimento com IA")
st.caption("Um time de agentes especialistas, cada um focado em resolver um tipo de problema.")

# Nomes e ícones de cada agente, para exibição
AGENTES_INFO = {
    "financeiro": {"nome": "Agente Financeiro", "icone": "💰"},
    "tecnico": {"nome": "Agente Suporte Técnico", "icone": "🛠️"},
}
if "mensagens" not in st.session_state:
    st.session_state.mensagens = []
if not st.session_state.mensagens:
    st.info("👋 Sou o Time! Descreva sua dúvida ou problema, e eu já direciono para o especialista certo do meu time.")

# Sidebar explicando o sistema
with st.sidebar:
    st.markdown("### 🎧 Time")
    st.caption("Um agente de triagem analisa sua mensagem e aciona automaticamente o especialista certo do time.")
    st.divider()
    st.markdown("**Meu time de especialistas:**")
    st.markdown("💰 Financeiro — pagamento, cobrança, fatura")
    st.markdown("🛠️ Suporte Técnico — login, erros, bugs")

# Histórico do chat
for msg in st.session_state.mensagens:
    avatar = "🧑‍💻" if msg["role"] == "user" else msg.get("icone", "🤖")
    with st.chat_message(msg["role"], avatar=avatar):
        if msg["role"] == "assistant":
            st.caption(f"Atendido por: {msg.get('agente_nome', '')}")
        st.write(msg["conteudo"])

# Input do usuário
pergunta = st.chat_input("Descreva sua dúvida ou problema...")

if pergunta:
    st.session_state.mensagens.append({"role": "user", "conteudo": pergunta})
    with st.chat_message("user", avatar="🧑‍💻"):
        st.write(pergunta)

    with st.spinner("Identificando o especialista certo..."):
        categoria = triagem(pergunta)

        if categoria == "financeiro":
            resposta = agente_financeiro(pergunta)
        else:
            resposta = agente_tecnico(pergunta)
            categoria = "tecnico"  # garante consistência se a IA responder algo inesperado

    info_agente = AGENTES_INFO.get(categoria, {"nome": "Especialista", "icone": "🤖"})

    with st.chat_message("assistant", avatar=info_agente["icone"]):
        st.caption(f"Atendido por: {info_agente['nome']}")
        st.write(resposta)

    st.session_state.mensagens.append({
        "role": "assistant",
        "conteudo": resposta,
        "icone": info_agente["icone"],
        "agente_nome": info_agente["nome"]
    })