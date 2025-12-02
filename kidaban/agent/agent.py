#from google.adk.agents.llm_agent import Agent
from google.adk.agents import Agent
from scripts.instructions import get_instructions
from scripts.tools import get_all_titles

root_agent = Agent(
    model='gemini-2.5-flash',
    name='kidaban',
    description='Agente de análise de similaridade de temas academicos.',
    instruction=get_instructions(),
    tools=[get_all_titles]
)