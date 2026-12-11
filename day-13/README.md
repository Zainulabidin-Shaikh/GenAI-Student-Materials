# Day 13: Chatbot with LangChain and Streamlit

Read [handout.pdf](handout.pdf), then open [app.py](app.py) in VS Code. The app is one Python file. Its numbered comments explain each section before the code runs.

We use the existing .env in the student repository root. Keep GROQ_API_KEY there. Packages are listed in the existing root requirements files, including langchain-groq. No .env or requirements file is needed inside day-13.

From the student repository root, run:

```powershell
.\.venv\Scripts\python.exe -m streamlit run day-13/app.py
```

Use the existing course environment. If you need to update its packages, use python -m pip install -r requirements.txt with that environment from the repository root.

Open the Local URL printed in the terminal. Keep that terminal running. Press Ctrl+C there to stop the app.

The sidebar keeps the provider and level controls, plus Explain and Practice modes. You can ask about any subject. There is one conversation, without a named-chat menu or a revision helper.

Groq uses the root API key. For Ollama, keep the local server running with qwen3:4b installed, then choose Ollama in the sidebar.

Messages are stored in day-13/outputs/study_chats.db. A refresh redraws the same conversation. Sidebar choices may return to their defaults. Clear chat intentionally removes the conversation.

Try explaining day and night, ask a follow-up, then refresh. Switch to Practice and ask for one question on the same subject.
