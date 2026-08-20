import streamlit as st
from groq import Groq
import PyPDF2
import pandas as pd

st.set_page_config(page_title="Agente Corporativo - Santos Pegasus", page_icon="🤖")

st.title("🤖 Agente Corporativo - Santos Pegasus Soluciones")
st.write("Base de conhecimento centralizada de RH, Financeiro, Jurídico e Engenharia.")

# Configuração da chave da API Groq na barra lateral
groq_api_key = st.sidebar.text_input("Insira sua Groq API Key:", type="password")

if not groq_api_key:
    st.info("Por favor, insira sua chave da API Groq na barra lateral para começar.", icon="🔑")
    st.stop()

# Inicializa o cliente da Groq
client = Groq(api_key=groq_api_key)

# Upload do documento pelo usuário (PDF ou CSV)
uploaded_file = st.sidebar.file_uploader("Carregue o documento corporativo (PDF ou CSV)", type=["pdf", "csv"])

# Função para extrair texto do PDF
def extract_pdf_text(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"
    return text

# Extração e leitura do contexto
context_text = ""
if uploaded_file is not None:
    file_type = uploaded_file.name.split('.')[-1].lower()
    try:
        if file_type == "pdf":
            context_text = extract_pdf_text(uploaded_file)
        elif file_type == "csv":
            df = pd.read_csv(uploaded_file)
            context_text = df.to_string()
        st.sidebar.success(f"Arquivo '{uploaded_file.name}' carregado e processado com sucesso!")
    except Exception as e:
        st.sidebar.error(f"Erro ao processar arquivo: {e}")

# Histórico de conversas da sessão
if "messages" not in st.session_state:
    st.session_state.messages = []

# Exibe mensagens anteriores no chat
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Entrada de pergunta do colaborador
if prompt := st.chat_input("Faça sua pergunta sobre o documento ou diretrizes da empresa:"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Consultando base de conhecimento via Groq..."):
            try:
                system_prompt = (
                    "Você é o Agente Corporativo da empresa Santos Pegasus Soluciones.\n"
                    "Responda às dúvidas dos colaboradores estritamente com base no contexto do documento fornecido abaixo.\n"
                    "Se a informação não estiver presente no contexto, responda exatamente: "
                    "'Não encontrei essa informação nos documentos disponíveis. Entre em contato com a área responsável (RH, Financeiro, Jurídico ou Engenharia).'\n\n"
                    f"--- CONTEXTO DO DOCUMENTO ---\n{context_text[:15000]}" # Limita caracteres se for muito longo
                )

                # Chamada da API Groq com Llama 3.3 70B
                chat_completion = client.chat.completions.create(
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": prompt}
                    ],
                    model="llama-3.3-70b-versatile",
                    temperature=0.2,
                )

                response_text = chat_completion.choices[0].message.content
                st.markdown(response_text)

                if uploaded_file:
                    st.caption(f"📄 **Fonte consultada:** {uploaded_file.name}")

                st.session_state.messages.append({"role": "assistant", "content": response_text})

            except Exception as e:
                st.error(f"Erro ao gerar resposta com a API Groq: {str(e)}")