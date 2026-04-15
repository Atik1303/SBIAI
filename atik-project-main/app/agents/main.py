import logging
import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage
from langgraph.prebuilt import create_react_agent

from app.agents.tools.tool import get_info
from app.agents.construct_prompt import construct_prompt

load_dotenv()

model = ChatGoogleGenerativeAI(
    # Keep model configurable because Gemini model availability changes over time.
    model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
    temperature=0,
)


async def chat_agent(query: str):
    try:
        tools = [get_info]

        agent = create_react_agent(
            model=model,
            tools=tools,
            prompt=construct_prompt(query=query),
        )

        result = await agent.ainvoke(
            {"messages": [("user", query)]}
        )

        messages = result.get("messages", [])
        final_message = next(
            (m.content for m in reversed(messages) if isinstance(m, AIMessage)),
            ""
        )

        return final_message

    except Exception as e:
        logging.exception("Agent failed")
        return {
            "error": str(e),
            "hint": (
                "Set a valid GEMINI_MODEL in your .env (for example: gemini-2.5-flash) "
                "and verify available models for your API key/project using ListModels."
            ),
        }
