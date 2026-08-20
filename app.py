import streamlit as st
from groq import Groq
import PyPDF2
import pandas as pd

st.set_page_config(page_title="Agente Corporativo - Santos Pegasus", page_icon="🤖")

st.title("🤖 Agente Corporativo - Santos Pegasus Soluciones")
st.write("Base de conhecimento centralizada")

# Busca a chave primeiro nos Secrets da Nuvem do Streamlit, depois no campo da sidebar
groq_api_key = st.secrets.get("GROQ_API_KEY", "")
if not groq_api_key:
    groq_api_key = st.sidebar.text_input("Insira sua Groq API Key:", type="password")

if not groq_api_key:
    st.info("Por favor, insira sua chave da API Groq para começar.", icon="🔑")
    st.stop()

client = Groq(api_key=groq_api_key)

# Upload de MÚLTIPLOS arquivos pelo usuário
uploaded_files = st.sidebar.file_uploader(
    "Carregue os documentos corporativos (PDF ou CSV)", 
    type=["pdf", "csv"], 
    accept_multiple_files=True
)

def extract_pdf_text(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"
    return text

# Extração e consolidação do contexto de todos os arquivos anexados
context_text = ""
loaded_file_names = []

if uploaded_files:
    for file in uploaded_files:
        file_type = file.name.split('.')[-1].lower()
        try:
            context_text += f"\n--- INÍCIO DO DOCUMENTO: {file.name} ---\n"
            if file_type == "pdf":
                context_text += extract_pdf_text(file)
            elif file_type == "csv":
                df = pd.read_csv(file)
                context_text += df.to_string()
            context_text += f"\n--- FIM DO DOCUMENTO: {file.name} ---\n"
            loaded_file_names.append(file.name)
        except Exception as e:
            st.sidebar.error(f"Erro ao processar '{file.name}': {e}")
            
    if loaded_file_names:
        st.sidebar.success(f"{len(loaded_file_names)} arquivo(s) carregado(s) com sucesso!")

# Histórico de conversas
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Faça sua pergunta sobre os documentos ou diretrizes da empresa:"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Consultando base de conhecimento via Groq..."):
            try:
                system_prompt = (
                    "Você é o Agente Corporativo da empresa Santos Pegasus Soluciones.\n"
                    "Responda às dúvidas estritamente com base no contexto dos documentos fornecidos abaixo.\n"
                    "Se a informação não estiver presente no contexto, responda exatamente: "
                    "'Não encontrei essa informação nos documentos disponíveis. Entre em contato com a área responsável (RH, Financeiro, Jurídico ou Engenharia).'\n\n"
                    f"--- CONTEXTO DOS DOCUMENTOS ---\n{context_text[:25000]}"
                )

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

                if loaded_file_names:
                    st.caption(f"📄 **Fontes consultadas:** {', '.join(loaded_file_names)}")

                st.session_state.messages.append({"role": "assistant", "content": response_text})

            except Exception as e:
                st.error(f"Erro ao gerar resposta com a API Groq: {str(e)}")