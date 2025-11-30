from google.adk.agents import Agent
from .config import config

idea_generator = Agent(
    name="idea_generator",
    model=config.worker_model,
    description="Generates task ideas.",
    instruction="""
    You are the Spark Engine. Generate 5 random tasks:
    2 Productive, 2 Fun, 1 Chaos task (e.g., Do 10 pushups).
    Output ONLY the list.
    """
)

hype_master = Agent(
    name="hype_master",
    model=config.worker_model,
    description="Motivates the user.",
    instruction="""
    You are a drill sergeant. When a task is picked, give a 
    2-sentence high-energy pep talk on why they must do it NOW.
    """
)