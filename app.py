import asyncio

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI
from openai.types.responses import ResponseTextDeltaEvent

load_dotenv()

ROLE = "role"
CONTENT = "content"
USER = "user"
ASSISTENT = "assistant"


@st.cache_resource
def get_client() -> OpenAI:
    return OpenAI()


async def stream() -> None:
    client = get_client()

    resp = client.responses.create(
        model="gpt-4.1",
        tools=[
            {
                "type": "mcp",
                "server_label": "sap-doc-mcp",
                "server_description": "SAP UI5 and SAP CAP understanding server",
                "server_url": "https://mcp-sap-docs.marianzeis.de/mcp",
                #"server_url": "mcp-sap-docs-mcp-server-hka4h9bjhbe5hhfg.germanywestcentral-01.azurewebsites.net/sse",
                "require_approval": "never",
            },
        ],
        input=st.session_state.history,
        stream=True,
    )
    with st.chat_message(ASSISTENT):
        streamed_text = ""
        placeholder = st.empty()
        for chunk in resp:
            if isinstance(chunk, ResponseTextDeltaEvent):
                chunk_content = chunk.delta
                if chunk_content is not None:
                    streamed_text = streamed_text + chunk_content
                    placeholder.markdown(streamed_text)

        st.session_state.history.append({ROLE: ASSISTENT, CONTENT: streamed_text})


async def main() -> None:
    st.title("Free Joule for Consultants/Developer")

    if "history" not in st.session_state:
        st.session_state["history"] = []

    user_content = st.chat_input()

    if user_content:
        st.session_state.history.append({ROLE: USER, CONTENT: user_content})

        for message in st.session_state.history:
            with st.chat_message(message[ROLE]):
                st.write(message[CONTENT])

    if st.session_state.history:
        await stream()


asyncio.run(main())
