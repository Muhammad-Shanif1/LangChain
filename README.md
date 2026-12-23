# LangChain Mastery & Generative AI Workflows

A modular collection of practical Python implementations demonstrating core **LangChain** concepts—from basic model invocations and prompt engineering to structured outputs, LCEL chains, and Retrieval-Augmented Generation (RAG) using **Google Gemini** and **Anthropic Claude**.

---

## 📂 Repository Structure

| Directory / File | Description |
| :--- | :--- |
| `LLMs/` | Basic text completion workflows using foundational LLM interfaces. |
| `ChatModels/` | Multi-turn conversational implementations using chat-tuned models (Gemini, Claude). |
| `EmbeddedModels/` | Text-to-vector embedding generation for semantic search and similarity tasks. |
| `Prompts/` | Dynamic prompt templates, few-shot prompting, and message placeholders. |
| `langchain-structured-output/` | Enforcing type-safe JSON/Pydantic schemas directly on LLM responses. |
| `OutputParsers/` | Parsing and formatting raw model outputs (`StrOutputParser`, `JsonOutputParser`, `PydanticOutputParser`). |
| `Runnable/` | Core primitives (`RunnableSequence`, `RunnableParallel`, `RunnableLambda`) for custom pipelines. |
| `Chains/` | End-to-end multi-step pipelines built with LangChain Expression Language (LCEL). |
| `RAG/` | Retrieval-Augmented Generation pipelines combining document loaders, vector stores, and retrievers. |
| `temperature.py` | Experiments demonstrating how temperature settings impact model creativity vs. determinism. |
| `template.json` | Reusable serialized prompt template configurations. |

---

## 🛠️ Tech Stack

* **Framework:** LangChain (`langchain`, `langchain-core`, `langchain-community`)
* **LLM Providers:** Google Gemini (`langchain-google-genai`), Anthropic Claude (`langchain-anthropic`)
* **Data Validation:** Pydantic
* **Language:** Python 3.10+

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com
cd LangChain
