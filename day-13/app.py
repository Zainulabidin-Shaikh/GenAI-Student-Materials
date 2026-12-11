# %% 1. Import the tools we use
# Streamlit draws the page, sidebar, and chat bubbles.
import streamlit as st

# Path finds folders. os reads the API key loaded from the root .env.
from pathlib import Path
import os
from dotenv import load_dotenv

# These two classes connect the same chat code to different providers.
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

# The prompt arranges messages. The parser returns reply text.
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

# SQLite keeps messages on disk. The wrapper loads and saves each exchange.
from langchain_community.chat_message_histories import SQLChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

# %% 2. Use our existing root .env and choose the chat icons
# load_dotenv searches upward from this script to find our existing root .env.
DAY_DIR = Path(__file__).resolve().parent
load_dotenv()

# These emoji are passed to avatar= when we draw a chat bubble.
USER_ICON = "👤"
BOT_ICON = "🤖"

# page_title labels the browser tab. page_icon sets its small icon.
st.set_page_config(page_title="KGP Talkie Chatbot", page_icon=BOT_ICON)
st.title("KGP Talkie Chatbot")
st.caption("Ask about any topic. Choose how you want the reply explained.")

# %% 3. Add the sidebar controls
# Everything inside this with block appears in the left sidebar.
# selectbox returns one chosen label. radio shows all choices at once.
with st.sidebar:
    st.header("Study settings")
    provider = st.selectbox("Model provider", ["Groq", "Ollama"])
    level = st.selectbox("Your level", ["Beginner", "Intermediate"])
    mode = st.radio("Study mode", ["Explain", "Practice"])
    clear_chat = st.button("Clear chat")

# %% 4. Keep one conversation on disk
# exist_ok=True lets us run this again when outputs already exists.
OUTPUT = DAY_DIR / "outputs"
OUTPUT.mkdir(exist_ok=True)
DB_URL = "sqlite:///" + str(OUTPUT / "study_chats.db")


# The wrapper calls this function to find a conversation in SQLite.
def get_session_history(session_id):
    return SQLChatMessageHistory(session_id=session_id, connection=DB_URL)


# Always use the same ID, including after a browser refresh.
# There is one local conversation, with no chat names or topic selector.
history = get_session_history("classroom")
if clear_chat:
    history.clear()

# %% 5. Redraw saved bubbles with our user and bot icons
# This loop reads SQLite on every run, so a refresh redraws the messages.
for message in history.messages:
    if message.type == "human":
        role, icon = "user", USER_ICON
    else:
        role, icon = "assistant", BOT_ICON
    with st.chat_message(role, avatar=icon):
        st.markdown(message.content)

# %% 6. Connect the selected provider
# Groq reads GROQ_API_KEY from the root .env loaded above.
if provider == "Groq":
    if not os.getenv("GROQ_API_KEY"):
        st.info("Add GROQ_API_KEY to the repository root .env, or choose Ollama.")
        st.stop()
    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0,       # Reduce variation in sampled wording.
        max_tokens=800,     # Leave room for a short teaching reply.
        reasoning_effort="low",
    )
else:
    # Ollama must be running, with qwen3:4b downloaded on this computer.
    llm = ChatOllama(
        model="qwen3:4b",
        temperature=0,
        num_predict=800,
        reasoning=False,    # Request a direct reply from this Qwen model.
    )

# %% 7. Choose the teaching instruction
# The mode changes how we answer, not which subjects we can discuss.
if mode == "Explain":
    instruction = "Explain the current question with one relevant example."
else:
    instruction = "Ask one practice question on the current topic. Give hints when asked."

# %% 8. Build the prompt and text chain
# The system message sets the style. History comes before the new question.
# Braces mark values we fill when a learner sends a message.
prompt = ChatPromptTemplate.from_messages([
    ("system", "We are the KGP Talkie learning team. Follow the learner's current topic. "
     "The learner's level is {level}. {instruction} "
     "Use simple English and define new terms. Keep the reply short. "
     "Say when you do not know. Do not invent personal facts."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}"),
])
# The pipe passes the prompt to the model, then turns its reply into text.
chain = prompt | llm | StrOutputParser()

# %% 9. Add the memory wrapper we learned earlier
# input is the current question. history matches our placeholder's name.
# Pass the history function itself, so the wrapper can call it later.
chat = RunnableWithMessageHistory(
    chain, get_session_history,
    input_messages_key="input",
    history_messages_key="history",
)

# %% 10. Read a question and stream the reply
# chat_input returns submitted text. A settings change alone sends no question.
question = st.chat_input("Ask a question")
if question:
    with st.chat_message("user", avatar=USER_ICON):
        st.markdown(question)
    try:
        with st.chat_message("assistant", avatar=BOT_ICON):
            # stream yields text chunks; write_stream draws each as it arrives.
            st.write_stream(chat.stream(
                {"input": question, "level": level, "instruction": instruction},
                config={"configurable": {"session_id": "classroom"}},
            ))
    except Exception:
        st.error("The request failed. Check your provider connection and model setup.")
    else:
        # The wrapper has saved both messages. Rerun to read them from SQLite.
        st.rerun()
