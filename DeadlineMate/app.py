import streamlit as st

from agent_core import build_graph, make_llm, run_agent


st.set_page_config(
    page_title="DeadlineMate",
    page_icon="📚",
    layout="centered"
)

st.title("📚 DeadlineMate")
st.caption("Your AI-powered assignment deadline coach.")

# Ask the visitor for their own Gemini API key.
with st.sidebar:
    st.header("Settings")
    api_key = st.text_input(
        "Gemini API Key",
        type="password",
        help="Your key is used for this session and is not saved by this app."
    )

    st.caption("Get a key from Google AI Studio.")

    if st.button("Clear chat"):
        st.session_state.messages = []
        st.session_state.history = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "history" not in st.session_state:
    st.session_state.history = []

# Display previous conversation messages.
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input.
question = st.chat_input("Ask me about your assignments...")

if question:
    if not api_key:
        st.warning("Please enter your Gemini API key in the sidebar.")
        st.stop()

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                llm = make_llm(api_key)
                graph = build_graph(llm)

                answer, steps, stopped, new_history = run_agent(
                    graph,
                    st.session_state.history,
                    question
                )

                st.session_state.history = new_history

                for index, step in enumerate(steps, start=1):
                    with st.expander(
                        f"Tool step {index}: {step['tool']}"
                    ):
                        st.write("Arguments:", step["args"])
                        st.write("Result:", step["result"])

                if stopped:
                    st.warning("The agent reached its step limit.")

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:
                st.error(
                    f"Something went wrong: {type(error).__name__}: {error}"
                )
