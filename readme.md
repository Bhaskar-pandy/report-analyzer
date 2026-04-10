# 🏥 CliniQ: AI Clinical Analysis Engine

**CliniQ** is a professional, high-performance **Clinical Laboratory AI Assistant**. Built on a modern **Retrieval-Augmented Generation (RAG)** pipeline, it is designed to ingest complex medical and lab reports (PDFs), automatically extract and structure critical clinical data, and provide an interactive AI chat interface for deep medical context exploration.

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)](https://www.langchain.com/)
[![Groq](https://img.shields.io/badge/Groq-f3d32e?style=for-the-badge)](https://groq.com/)

---

## 🚀 Enterprise Features

- **Automated Demographics & Data Extraction**: Advanced NLP routines strip away PDF noise and extract Patient Demographics alongside vital laboratory metrics.
- **Instant Clinical Reporting**: Uses **Groq's Llama 3.1 8B** model to instantly evaluate raw text and generate a structured **Clinical Laboratory Summary Report**, complete with severity assessments, abnormality flags, and actionable clinical advisory notes.
- **Downloadable Standardized Reports**: Export the generated AI clinical insights directly into a highly-formatted, professional Markdown document.
- **History-Aware Clinical Chat**: Ask complex medical questions about the uploaded documents. The application maintains conversational context using semantic vector search.
- **Modular, Professional UI**: A clean, scalable Streamlit interface mimicking enterprise medical software. 

---

## 🛠️ Architecture & Workflow

CliniQ is built on a deliberately layered architecture (`src/`) targeting high maintainability and performance:

### 1. Ingestion & NLP Cleaning (`src/document_processor.py`)
When a user uploads clinical PDFs, the application extracts raw text via `PyPDF2`. A stringent regex-based cleaning pipeline strips out boilerplate noise (e.g., repeating page numbers, logos, spacing artifacts) ensuring the LLM only evaluates relevant clinical data. The processed text is then chunked into optimized 1000-character segments.

### 2. AI Services & RAG Pipeline (`src/ai_services.py`)
- **Report Generation Engine**: CliniQ passes the sanitized text into a carefully engineered LLM prompt targeting Llama 3.1 8B. The model acts as a clinical pathologist, formatting the data into a strict schema (Panels, Risks, Impressions).
- **Vector Embeddings**: Text chunks are tokenized using `HuggingFaceEmbeddings` (`all-MiniLM-L6-v2`) and indexed locally using `FAISS` for rapid, zero-latency similarity search.
- **RAG Chat Chain**: A custom LangChain history-aware retriever combines chat history with FAISS contextual lookups, ensuring the AI can answer follow-up medical queries accurately based *only* on the provided documents.

### 3. Presentation Layer (`app.py`, `src/ui/`)
The front-end acts as a lightweight orchestrator connecting the AI services to the user. It features a custom-styled, professional CSS interface mimicking premium clinical dashboards, complete with status badges, progress loaders, and clear chat separations.

---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/Bhaskar-pandy/My-report.git
cd My-report
```

### 2. Environment Setup
Create and activate a virtual environment:
```bash
# macOS/Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
.\venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configuration
Create a `.env` file in the root directory and add your API keys:
```env
GROQ_API_KEY=your_groq_api_key_here
HUGGINGFACEHUB_API_TOKEN=your_huggingface_token_here
```

---

## 🏃 Running the Application

Launch the CliniQ dashboard local server:
```bash
streamlit run app.py
```

---

## 📂 Project Structure

```text
.
├── app.py                      # Main Streamlit Orchestrator
├── src/
│   ├── ui/                     # Modular Presentation Layer
│   │   ├── sidebar.py          # Upload and Processing Controls
│   │   └── chat_interface.py   # RAG Chat and Report View
│   ├── document_processor.py   # PDF NLP, Text Extraction & Cleaning
│   └── ai_services.py          # LLM Prompting, FAISS VectorStore, & Chains
├── htmlTemplates.py            # Global Design System (Custom CSS & Avatars)
├── requirements.txt            # System dependencies
└── .env                        # Private Environment Variables
```

---
*⚠️ **Disclaimer**: CliniQ is an AI-assisted clinical summary tool for informational purposes only. All clinical decisions must be made by a qualified and licensed medical professional.*