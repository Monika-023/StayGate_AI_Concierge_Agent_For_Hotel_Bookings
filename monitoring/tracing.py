from langfuse.langchain import CallbackHandler

from monitoring.langfuse_config import langfuse

langfuse_handler = CallbackHandler()


def flush_traces():
    langfuse.flush()