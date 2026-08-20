# 🤖 Agente IA Corporativo — Santos Pegasus Soluciones

Agente de Inteligência Artificial para centralização e consulta de base de conhecimento corporativa. 
Desenvolvido para o **Challenge Alura Agente**.

## 🚀 Aplicação em Produção
> 🔗 **Link da Aplicação:** [Acesse o Agente Pegasus no Streamlit Cloud](https://agente-pegasus-zlmewyj67fyddluelcfknl.streamlit.app/) *(substitua pelo seu link público real)*

---

## 📸 Demonstração da Execução em Nuvem

![Demonstração da Aplicação](https://via.placeholder.com/800x450.png?text=Print+da+Aplicacao+no+Streamlit+Cloud)  
*(Substitua a imagem acima pelo print/vídeo da sua aplicação rodando no navegador)*

---

## 📌 Descrição Geral
O **Agente Pegasus** é uma solução conversacional centralizada capaz de processar múltiplos documentos corporativos simultaneamente (manuais em PDF e planilhas CSV). Utilizando a técnica de RAG (Recuperação Aumentada por Geração) e um prompt de sistema rigoroso, o agente limita suas respostas estritamente aos documentos oficiais fornecidos, citando as fontes consultadas e direcionando o colaborador às áreas responsáveis caso a informação não esteja documentada.

---

## 🏗️ Arquitetura da Solução

```text
[ Colaborador ] 
       │
       ▼
[ Interface Web (Streamlit) ] ◄── [ Upload de Múltiplos Arquivos (PDF/CSV) ]
       │
       ▼
[ Processamento & Extração ] ──► Leitura estruturada via PyPDF2 e Pandas
       │
       ▼
[ Prompts & Guardrails ] ──────► Restrição de contexto (anti-alucinação)
       │
       ▼
[ Motor de IA (Groq API) ] ────► Modelo de alta velocidade: `openai/gpt-oss-20b`
       │
       ▼
[ Resposta Estruturada ] ──────► Resposta direta + Citação automática de fontes
```

---

## 🛠️ Tecnologias e Ferramentas

| Categoria | Tecnologia | Descrição / Função |
| :--- | :--- | :--- |
| **Linguagem** | Python 3.10+ | Linguagem base do projeto |
| **Interface Web** | Streamlit | Framework para criação da interface de chat interativa |
| **Provedor de LLM** | Groq API | Infraestrutura de inferência de altíssima velocidade |
| **Modelo de IA** | `openai/gpt-oss-20b` | Modelo de linguagem responsável por sintetizar as respostas |
| **Processamento PDF** | PyPDF2 | Leitura e extração do conteúdo textual dos arquivos PDF |
| **Processamento CSV** | Pandas | Leitura e estruturação de tabelas e planilhas CSV |
| **Hospedagem / Deploy**| Streamlit Cloud | Plataforma de nuvem gerenciada sincronizada com o GitHub |
| **Versionamento** | Git e GitHub | Controle de versão e repositório público do projeto |

---

## ⚡ Como Executar o Projeto Localmente

### Pré-requisitos
* Python 3.10 ou superior.
* Chave de API obtida no portal da [Groq Console](https://console.groq.com/).

### Passo a Passo

1. **Clone este repositório:**
   ```bash
   git clone [https://github.com/TatianeIvanof/Agente-Pegasus.git](https://github.com/TatianeIvanof/Agente-Pegasus.git)
   cd Agente-Pegasus
   ```

2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Execute a aplicação:**
   ```bash
   streamlit run app.py
   ```

4. **Acesse no navegador:**  
   Abra `http://localhost:8501` e informe sua chave da API Groq na barra lateral para iniciar o uso.

---

## 💬 Exemplos de Uso do Agente

**Exemplo 1 (Engenharia & Resiliência):**
* **Pergunta:** *"Qual o procedimento ao identificar um incidente grave segundo o manual?"*
* **Resposta:** *"De acordo com o documento, em incidentes graves deve-se acionar imediatamente o canal emergencial de engenharia, isolar os microsserviços afetados e notificar a equipe de infraestrutura OCI."*
* **Fonte Consultada:** `Manual Maestro de Resiliência e Resposta a Incidentes — Santo Pegasus (v7.0).pdf`

**Exemplo 2 (Controle de Alucinação / Fallback):**
* **Pergunta:** *"Qual é o valor do vale-refeição mensal?"*
* **Resposta:** *"Não encontrei essa informação nos documentos disponíveis. Entre em contato com a área responsável (RH, Financeiro, Jurídico ou Engenharia)."*