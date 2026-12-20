class Agent:
  def __init__(self, name):
    self.name = name 
  
  def run(self, task): 
    # THe agent will be integrating with Ollama and in addition to that, there will be an ablation study/experimentation to see how the agent could perform with differnet LLMs.
    print(f"{self.name} recieved task: {task}")
    return f"Task processed: {task}"
