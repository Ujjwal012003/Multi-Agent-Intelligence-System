from crewai import Agent, Crew, Process, Task
import yaml
import os
from crewai_tools import SerperDevTool

# Helper to load yaml config
def load_config(file_path):
    with open(file_path, 'r') as f:
        return yaml.safe_load(f)

class DebateCrew:
    def __init__(self):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        self.agents_config = load_config(os.path.join(current_dir, 'config', 'agents.yaml'))
        self.tasks_config = load_config(os.path.join(current_dir, 'config', 'tasks.yaml'))

    def debater(self):
        return Agent(
            role=self.agents_config['debater']['role'],
            goal=self.agents_config['debater']['goal'],
            backstory=self.agents_config['debater']['backstory'],
            verbose=True,
            tools=[SerperDevTool()]
        )

    def judge(self):
        return Agent(
            role=self.agents_config['judge']['role'],
            goal=self.agents_config['judge']['goal'],
            backstory=self.agents_config['judge']['backstory'],
            verbose=True
        )

    def propose_task(self):
        return Task(
            description=self.tasks_config['propose']['description'],
            expected_output=self.tasks_config['propose']['expected_output'],
        )

    def oppose_task(self):
        return Task(
            description=self.tasks_config['oppose']['description'],
            expected_output=self.tasks_config['oppose']['expected_output'],
        )
        
    def decide_task(self):
        return Task(
            description=self.tasks_config['decide']['description'],
            expected_output=self.tasks_config['decide']['expected_output'],
        )

    def run(self, topic):
        inputs = {'topic': topic}
        
        # Instantiate agents
        debater_agent = self.debater()
        judge_agent = self.judge()
        
        # Instantiate tasks
        propose_t = self.propose_task()
        propose_t.agent = debater_agent
        
        oppose_t = self.oppose_task()
        oppose_t.agent = debater_agent
        
        decide_t = self.decide_task()
        decide_t.agent = judge_agent
        
        # Create Crew
        crew = Crew(
            agents=[debater_agent, judge_agent],
            tasks=[propose_t, oppose_t, decide_t],
            process=Process.sequential,
            verbose=True,
        )

        result = crew.kickoff(inputs=inputs)
        return result
