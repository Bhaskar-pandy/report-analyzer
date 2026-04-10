from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain.chains import create_history_aware_retriever, create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder


def generate_clinical_report(text):
    """
    Takes cleaned clinical text and runs it through the LLM to generate a professional
    clinical lab summary report aligned with the structure of a real clinical document.
    
    Output mirrors a structured Clinical Laboratory Summary Report with:
      - Patient Demographics
      - Laboratory Findings per panel (with Test, Result, Reference, Status, Clinical Note)
      - Risk Assessment
      - Significant Findings
      - Clinical Impression
      - Advisory Notes
    """
    llm = ChatGroq(model_name="llama-3.1-8b-instant")

    prompt = f"""
You are a professional clinical pathologist AI assistant. Analyze the following medical/lab report text
and produce a comprehensive, structured Clinical Laboratory Summary Report.

Extract all available data and format the output EXACTLY as shown below.
Use 'Not Mentioned' if a field is not found. Do NOT use markdown headings with # or emojis.
Use plain-text formatting with pipes and dashes as shown.

=====================================================
CLINICAL LABORATORY SUMMARY REPORT
=====================================================

PATIENT DEMOGRAPHICS
--------------------
Name             : [Patient Full Name or 'Not Mentioned']
Age / Gender     : [Age] / [Male/Female/Other]
Patient ID       : [ID if mentioned, else 'Not Mentioned']
Sample Collected : [Collection Date]
Report Date      : [Report Date]
Referred By      : [Doctor name or 'Self']
Laboratory       : [Lab Name and City/Location]

=====================================================
LABORATORY FINDINGS
=====================================================

For EACH test panel found (e.g., Glycemic Panel, Lipid Profile, Urinalysis, CBC, LFT, KFT, etc.),
output the following block. Include ALL tests found in the document.

[Panel Name - e.g., Glycemic / Diabetes Panel]
-----------------------------------------------
Test                    | Result         | Reference       | Status   | Clinical Note
------------------------+----------------+-----------------+----------+-----------------------------------
[Test Name]             | [Value + Unit] | [Normal Range]  | Normal / High / Low / Critical | [1-line clinical interpretation]

[Next Panel Name - e.g., Lipid Profile]
-----------------------------------------------
Test                    | Result         | Reference       | Status   | Clinical Note
------------------------+----------------+-----------------+----------+-----------------------------------
[Test Name]             | [Value + Unit] | [Normal Range]  | Normal / High / Low / Critical | [1-line clinical interpretation]

(... repeat for every panel found in the document)

=====================================================
RISK ASSESSMENT
=====================================================
Metabolic Risk    : [Low / Moderate / High]
Cardiovascular    : [Low / Moderate / High]
Renal Risk        : [None / Low / Moderate / High]
Other Risk        : [None or specify]

=====================================================
SIGNIFICANT FINDINGS
=====================================================
[Write a single concise sentence. If everything is normal, write:
"No significant abnormalities detected. All reported values fall within their respective reference ranges."
If not, list each abnormal test and its deviation clearly.]

=====================================================
CLINICAL IMPRESSION
=====================================================
[Write a professional 3-4 sentence clinical paragraph. Refer to the patient by name if available.
Summarize overall health status, key normal findings, any concerning values, and recommended monitoring.]

=====================================================
ADVISORY NOTE
=====================================================
1. [First recommendation based on the findings]
2. [Second recommendation or lifestyle advice]
3. [Follow-up test or specialist consultation if needed]

-------------------------------------------------------
DISCLAIMER: This report is an AI-assisted clinical summary for informational purposes only.
All clinical decisions must be made by a qualified and licensed medical professional.
This document is not valid for medico-legal purposes.
Status: DRAFT
-------------------------------------------------------

TEXT TO ANALYZE:
{text[:5000]}
"""

    response = llm.invoke(prompt)
    return response.content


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
