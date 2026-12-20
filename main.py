from agent import Agent 
from config import AGENT_NAME
def main(): 
  agent = Agent(AGENT_NAME)
  result = agent.run("Analyze manufacturing defects")
  print(result)

if __name__ == "__main__":
  main()