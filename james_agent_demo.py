from google.adk.agents.llm_agent import Agent
from google.adk.tools import google_search
from google.adk.agents import SequentialAgent

def basic_addition(a: int, b: int) -> int:
    """
    Adds two integers together.
    """
    return a + b

root_agent = Agent(
    model='gemma-4-26b-a4b-it',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
    tools=[google_search, basic_addition]
)
