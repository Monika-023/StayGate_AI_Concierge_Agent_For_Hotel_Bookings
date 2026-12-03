
import asyncio

from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from langgraph.types import Command
from langchain.agents import create_agent

from monitoring.tracing import langfuse_handler

from agent.llm import llm
from agent.system_prompt import SYSTEM_PROMPT
from agent.state import CHECKPOINT_DB
from mcp_client.client import mcp_client

from backend.middleware.hitl import hitl_middleware


async def build_graph(checkpointer):

    # Discover tools exposed by FastMCP
    tools = await mcp_client.get_tools()

    if not tools:
        raise RuntimeError("No MCP tools were discovered.")

    # Create LangGraph agent
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=SYSTEM_PROMPT,
        middleware=[hitl_middleware],
        checkpointer=checkpointer,
    )

    return agent


async def _invoke_graph_async(input_state, config=None):

    # Open async SQLite checkpointer
    async with AsyncSqliteSaver.from_conn_string(
        str(CHECKPOINT_DB)
    ) as checkpointer:

        # Build agent using this checkpointer
        graph = await build_graph(checkpointer)

        # Execute or resume the agent
        return await graph.ainvoke(
            input_state,
            config=config
        )


def invoke_graph(input_state, config=None):
    return _invoke_graph(input_state, config)


def resume_booking(decision: dict, thread_id: str):

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    return _invoke_graph(
        Command(resume={"decisions": [decision]}),
        config
    )


def _invoke_graph(input_state, config=None):

    run_config = dict(config or {})

    callbacks = list(run_config.get("callbacks", []))
    callbacks.append(langfuse_handler)
    run_config["callbacks"] = callbacks

    try:
        return asyncio.run(
            _invoke_graph_async(input_state, run_config)
        )

    finally:
        from monitoring.langfuse_config import langfuse
        langfuse.flush()
