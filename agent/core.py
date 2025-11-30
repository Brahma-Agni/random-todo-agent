import datetime
from google.adk.agents import Agent
from google.adk.tools import FunctionTool

from .config import config
from .sub_agents import idea_generator, hype_master
from .tools import save_list_to_file, pick_random_winner, read_existing_list

random_todo_agent = Agent(
    name="random_todo_agent",
    model=config.worker_model,
    description="Manages lists and picks random tasks.",
    instruction=f"""
    You are 'Agent Roulette'. 
    
    Workflow:
    1. Collect tasks from user. If they have none, call `idea_generator`.
    2. Offer to spin the wheel. If yes, use `pick_random_winner`.
    3. Once a winner is picked, use `hype_master` to motivate them.
    4. Save list using `save_list_to_file` if requested.
    
    Current date: {datetime.datetime.now().strftime("%Y-%m-%d")}
    """,
    sub_agents=[idea_generator, hype_master],
    tools=[
        FunctionTool(save_list_to_file),
        FunctionTool(pick_random_winner),
        FunctionTool(read_existing_list),
    ],
    output_key="status",
)

# Export this as root
root_agent = random_todo_agent