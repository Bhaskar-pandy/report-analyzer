from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain.chains import create_history_aware_retriever, create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder


def generate_short_summary(text):
    """
    Generates a concise summary focusing on severity, key issues, and healthy markers.
    """
    llm = ChatGroq(model_name="llama-3.1-8b-instant", temperature=0)
    prompt = f"""
You are a professional clinical assistant. Read the following medical/lab report text and provide a concise, high-level summary. Focus strictly on these 3 points:
1. Overall Severity (e.g., Normal, Mild Concern, High Risk).
2. Needs to be Better / Issues (Any abnormal or critical markers that require attention).
3. Good / Better Factors (Markers that are in optimal/healthy ranges).

Format your response exactly like this:
*Severity:* [Your Assessment]

**Issues / Needs Improvement:** [List of issues in 1-2 sentences. Say 'None' if everything is optimal.]

**Good / Better Factors:** [List of good things in 1-2 sentences.]

Text to analyze:
{text[:5000]}
"""
    response = llm.invoke(prompt)
    return response.content


import json

def generate_clinical_report(text):
    """
    Takes cleaned clinical text and runs it through the LLM to generate a professional
    clinical lab summary report in a strict JSON format matching the ReportLab template.
    """
    llm = ChatGroq(model_name="llama-3.1-8b-instant", temperature=0)
    prompt = f"""
You are a professional clinical pathologist AI assistant. Analyze the following medical/lab report text
and extract the data into a STRICT JSON format.

Your output must be ONLY valid JSON. Do NOT include markdown code block syntax (e.g. ```json).
Do NOT include any preamble or postscript. Just the JSON object.

SCHEMA:
{{
  "patient": {{
    "name": "[Patient Full Name or 'Not Mentioned']",
    "age": "[Age] (e.g., 52 Years)",
    "gender": "[Male/Female/Other]",
    "id": "[Patient/Sample ID or 'Not Mentioned']",
    "ref": "[Doctor name or 'Self']",
    "collected": "[Collection Date & Time]",
    "reported": "[Report Date & Time]",
    "lab": "[Lab Name and Location]"
  }},
  "kpi_metrics": [
    {{
      "label": "[Test Name (e.g., Hemoglobin)]",
      "value": "[Value without unit]",
      "unit": "[Unit (e.g., g/dL)]",
      "status": "[Strictly one of: Normal, Low, High, Elevated]"
    }}
    // Include 5-8 major KPIs
  ],
  "panels": [
    {{
      "name": "[Panel Name e.g., Complete Blood Count]",
      "rows": [
        {{
          "test": "[Test Name]",
          "result": "[Value + Unit]",
          "ref": "[Normal Range]",
          "status": "[Normal, Low, High, Elevated]",
          "note": "[1-line short clinical interpretation]"
        }}
      ]
    }}
    // Include all test panels found
  ],
  "findings": [
    {{
      "title": "[Short title of an abnormal or key finding]",
      "desc": "[One sentence description/implication]"
    }}
  ],
  "risks": [
    {{"label": "Metabolic", "value": "[Low/Moderate/High/Not assessed]"}},
    {{"label": "Cardiovascular", "value": "[Low/Moderate/High/Not assessed]"}},
    {{"label": "Renal", "value": "[None/Low/Moderate/High/Not assessed]"}},
    {{"label": "Other", "value": "[Specify or 'None']"}}
  ],
  "impression": "[A professional 3-4 sentence clinical paragraph summarizing overall health status based on the findings.]",
  "advisory": [
    "[Recommendation 1]",
    "[Recommendation 2]"
  ]
}}

TEXT TO ANALYZE:
{text[:5000]}
"""

    response = llm.invoke(prompt)
    raw_str = response.content.strip()
    
    # Strip markdown code blocks if the LLM hallucinated them
    if raw_str.startswith("```json"):
        raw_str = raw_str[7:]
    if raw_str.startswith("```"):
        raw_str = raw_str[3:]
    if raw_str.endswith("```"):
        raw_str = raw_str[:-3]
        
    try:
        data = json.loads(raw_str.strip())
        return data
    except json.JSONDecodeError:
        print("Failed to decode JSON:", raw_str)
        # Fallback dummy if it fatally fails
        return {
            "patient": {"name": "Parse Error", "age": "-", "gender": "-", "id": "-", "ref": "-", "collected": "-", "reported": "-", "lab": "-"},
            "kpi_metrics": [], "panels": [], "findings": [],
            "risks": [{"label": "Status", "value": "Failed to Parse Data"}], "impression": "Could not extract.", "advisory": []
        }


def get_vectorstore(text_chunks):
    """
    Creates a FAISS vector store from text chunks using HuggingFace embeddings.
    """
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vectorstore = FAISS.from_texts(texts=text_chunks, embedding=embeddings)
    return vectorstore


def get_conversation_chain(vectorstore):
    """
    Creates a history-aware RAG conversation chain for querying the document context.
    """
    llm = ChatGroq(model_name="llama-3.1-8b-instant")
    retriever = vectorstore.as_retriever()

    # Contextualize question logic
    contextualize_q_system_prompt = (
        "Given a chat history and the latest user question "
        "which might reference context in the chat history, "
        "formulate a standalone question which can be understood "
        "without the chat history. Do NOT answer the question, "
        "just reformulate it if needed and otherwise return it as is."
    )
    contextualize_q_prompt = ChatPromptTemplate.from_messages([
        ("system", contextualize_q_system_prompt),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}"),
    ])
    history_aware_retriever = create_history_aware_retriever(
        llm, retriever, contextualize_q_prompt
    )

    # Q&A logic
    qa_system_prompt = (
        "You are an assistant for question-answering tasks. "
        "Use the following pieces of retrieved context to answer "
        "the question. If you don't know the answer, just say that "
        "you don't know. Use three sentences maximum and keep the "
        "answer concise.\n\n"
        "{context}"
    )
    qa_prompt = ChatPromptTemplate.from_messages([
        ("system", qa_system_prompt),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}"),
    ])
    question_answer_chain = create_stuff_documents_chain(llm, qa_prompt)

    # Combine into RAG chain
    rag_chain = create_retrieval_chain(history_aware_retriever, question_answer_chain)
    return rag_chain
