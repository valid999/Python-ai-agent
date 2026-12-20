class Agent:
  def __init__(self, name):
    self.name = name 
  
  def run(self, task):
    print(f"{self.name} recieved task: {task}")
    return f"Task processed: {task}"
