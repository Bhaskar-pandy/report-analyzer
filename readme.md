# 🏥 CliniQ AI Engine
*(Formerly DrStore)*

**CliniQ AI Engine** is a professional, high-performance **Clinical Laboratory AI Assistant**. Built on a modern **Retrieval-Augmented Generation (RAG)** pipeline and deterministic JSON extraction, it is designed to ingest complex medical and lab reports (PDFs), automatically extract and structure critical clinical data, and export it into highly-styled medical documents or interactive AI conversations.

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)](https://www.langchain.com/)
[![Groq](https://img.shields.io/badge/Groq-f3d32e?style=for-the-badge)](https://groq.com/)
[![ReportLab](https://img.shields.io/badge/ReportLab-4.4.10-EF3E36?style=for-the-badge)](https://www.reportlab.com/)

---

## 🚀 Enterprise Features

- **Automated Demographics & Data Extraction**: Advanced NLP routines strip away PDF noise and extract Patient Demographics alongside vital laboratory metrics.
- **Strict JSON AI Extraction**: Uses **Groq's Llama 3.1 8B** model to lock in deterministic accuracy, translating unstructured laboratory text into highly-structured clinical JSON schemas.
- **Quick Clinical Abstracts(Summary)**: Instantly generate a concise "Quick Abstract" focusing purely on **Severity**, **Needs Improvement / Issues**, and **Good Factors**.
- **Professional ReportLab PDF Export**: Export the AI findings directly into a beautifully-styled, clinical-grade **Native PDF**. This incorporates customized UI components (such as KPI color-coded badges, dynamic Medical Panels, and dual-column Risk Assessments)—completely surpassing standard text-based conversions.
- **History-Aware Clinical Chat**: Ask complex medical questions about the uploaded documents directly from the UI. The application maintains conversational context using semantic vector search and generates styled AI avatar bubbles.
- **Modular, Premium UI**: A clean, scalable Streamlit interface featuring gradient buttons, floating glassmorphism components, structured column layouts, and modern typography customized for a clinical feel.

---

## 🛠️ Architecture & Workflow

CliniQ AI Engine is built on a purposefully layered architecture (`src/`) targeting high maintainability and layout perfection:

### 1. Ingestion & NLP Cleaning (`src/document_processor.py`)
When a user uploads clinical PDFs, the application extracts raw text via `PyPDF2`. A stringent regex-based cleaning pipeline strips out boilerplate noise ensuring the LLM isolates relevant data. 

### 2. AI Services & Determinism (`src/ai_services.py`)
- **Report Generation Engine**: The sanitized text is passed to `Llama 3.1`. We enforce `temperature=0` alongside a master schema. This forces the LLM to output a JSON dictionary consisting of `patient`, `kpi_metrics`, `panels`, and `advisories` instead of unreliable text blocks.
- **Vector Embeddings**: Text chunks are tokenized using `HuggingFaceEmbeddings` and indexed locally using `FAISS` for rapid, zero-latency similarity search.
- **RAG Chat Chain**: A custom LangChain history-aware retriever combines chat history with FAISS contextual lookups.

### 3. ReportLab UI Engineering (`src/document_exporter.py`)
Instead of simple Markdown, we dynamically render the exported PDF using `ReportLab`. The system intercepts the AI's JSON output and maps it directly to styled `<Table>` and `<ParagraphStyle>` objects. Blood test results are automatically color-coded `Green/Red/Amber` natively inside the PDF builder.

### 4. Presentation Layer (`app.py`, `src/ui/`, `htmlTemplates.py`)
The front-end is orchestrated dynamically, utilizing specific `<style>` injections from `htmlTemplates.py`. It includes advanced alignment controls for responsive chat components and download buttons.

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

Launch the local server:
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
│   │   ├── sidebar.py          # Upload, Branding, and Analysis Controls
│   │   └── chat_interface.py   # RAG Chat UI, Summary Toggles, PDF Downloads
│   ├── document_processor.py   # NLP, Text Extraction & Chunking
│   ├── ai_services.py          # Deterministic JSON Prompting & VectorStore
│   └── document_exporter.py    # ReportLab Template Engine (PDF Builder)
├── htmlTemplates.py            # Global UI Design System & Chat Bubbles
├── requirements.txt            # System dependencies
└── .env                        # Private Environment Variables
```

---
*⚠️ **Disclaimer**: CliniQ AI Engine is an AI-assisted clinical summary tool for informational purposes only. All clinical decisions must be made by a qualified and licensed medical professional.*