import streamlit as st
import pandas as pd

# 1. Configuração da "Memória" (Session State)
if 'professores' not in st.session_state:
    st.session_state.professores = []
if 'turmas' not in st.session_state:
    st.session_state.turmas = []

# 2. Barra Lateral para Navegação (como os botões da sua foto)
st.sidebar.title("Menu CLIC")
pagina = st.sidebar.radio("Ir para:", 
    ["Painel Inicial", "Ciclos", "Localidades", "Turmas", "Professores", "Aulas", "Encontros", "Chamadas"])

# --- PÁGINA INICIAL ---
if pagina == "Painel Inicial":
    st.title("🚀 Painel CLIC")
    st.info("Selecione uma opção no menu lateral para gerenciar o sistema.")

# --- PÁGINA PROFESSORES ---
elif pagina == "Professores":
    st.title("👨‍🏫 Professores")
    
    # Formulário para "Novo Professor"
    with st.expander("➕ Adicionar Novo Professor"):
        nome = st.text_input("Nome")
        email = st.text_input("Email")
        telefone = st.text_input("Telefone")
        if st.button("Salvar Professor"):
            st.session_state.professores.append({
                "ID": len(st.session_state.professores) + 1,
                "Nome": nome,
                "Email": email,
                "Telefone": telefone
            })
            st.success("Professor cadastrado!")

    # Exibição da Tabela (como na sua Screenshot_20260406-105507)
    if st.session_state.professores:
        df_prof = pd.DataFrame(st.session_state.professores)
        st.table(df_prof) # st.table renderiza uma tabela estática limpa
    else:
        st.warning("Nenhum professor cadastrado.")

# --- PÁGINA CHAMADAS ---
elif pagina == "Chamadas":
    st.title("📋 Chamadas")
    st.button("Nova Chamada", type="primary")
    
    # Tabela vazia como na sua Screenshot_20260406-105538
    cols = ["ID", "Aula", "Presenças", "Faltas", "Ações"]
    df_vazio = pd.DataFrame(columns=cols)
    st.dataframe(df_vazio, use_container_width=True)

