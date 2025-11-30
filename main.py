import sys
from agent.core import root_agent

def main():
    print("--- RANDOM TO-DO AGENT INITIALIZED ---")
    print("Type 'quit' to exit.\n")
    
    # Initialize history or context if your specific ADK version requires it
    # Here we simulate a simple chat loop
    
    while True:
        user_input = input("USER: ")
        if user_input.lower() in ["quit", "exit"]:
            break
        
        # Invoke the agent
        # Note: The syntax below depends on your specific ADK version.
        # It might be agent.run(), agent.chat(), or agent.invoke()
        try:
            response = root_agent.invoke(user_input)
            print(f"\nAGENT: {response}\n")
        except Exception as e:
            print(f"Error executing agent: {e}")

if __name__ == "__main__":
    main()