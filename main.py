from agent import Agent 
from config import AGENT_NAME
def main(): 
  agent = Agent(AGENT_NAME)
  result = agent.run("Analyze manufacturing defects, and give report of the current workflow please in details, then send the report into the desired department")
  print(result)

if __name__ == "__main__":
  main()