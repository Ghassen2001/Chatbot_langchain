# Role-based Chatbot (Streamlit + LangChain + Google Gemini)

This project is a simple Streamlit web app that implements a **role-based chatbot** using:

- `langchain-google-genai` with the `gemini-2.5-flash` model
- A small `ChatbotWithRole` class adapted from a Jupyter notebook assignment
- Streamlit's chat UI components (`st.chat_input`, `st.chat_message`)

The chatbot behavior is controlled by different **personas** (system prompts):

- **Brief** – answers as concisely as possible  
- **Curious** – asks reflective questions to deepen the discussion  
- **Vocabulary-rich** – uses more advanced and uncommon vocabulary  

---

## 1. Project Structure

Basic layout (single-file app):

```text
.
├── app.py            
├── requirements.txt
└── README.md
