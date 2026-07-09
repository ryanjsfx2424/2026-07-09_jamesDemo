from google.adk.agents.llm_agent import Agent
from google.adk.agents import SequentialAgent

def basic_addition(a: int, b: int) -> int:
    """
    Adds two integers together.
    """
    return a + b

root_agent = Agent(
    model='gemma-4-26b-a4b-it',
    tools=[google_search, basic_addition]
)
