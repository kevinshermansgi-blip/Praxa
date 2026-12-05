import streamlit as st
import praxa_rag

st.title("Praxa")
st.caption("Ask me about current Broadway and West End shows.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

def show_message(message: dict[str, str]) -> None:
    """Render one chat message, with its sources in a collapsible section."""
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            with st.expander("Sources"):
                st.markdown(message["sources"])

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    show_message(message)

# React to user input
if prompt := st.chat_input("Ask a question about the theatre"):
    user_message = {"role": "user", "content": prompt}
    show_message(user_message)
    st.session_state.messages.append(user_message)

    with st.spinner("Searching theatre documents..."):
        try:
            result = praxa_rag.answer_and_sources(prompt)
            assistant_message = {"role": "assistant",
                                 "content": result["answer"],
                                 "sources": result["sources"]}
        except Exception as e:
            assistant_message = {"role": "assistant",
                                 "content": f"Sorry, something went wrong: {e}"}

    show_message(assistant_message)
    st.session_state.messages.append(assistant_message)
