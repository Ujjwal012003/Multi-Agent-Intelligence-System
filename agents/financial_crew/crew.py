from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
import yaml
import os
from crewai_tools import SerperDevTool

# Helper to load yaml config
def load_config(file_path):
    with open(file_path, 'r') as f:
        return yaml.safe_load(f)

class FinancialCrew:
    def __init__(self):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        self.agents_config = load_config(os.path.join(current_dir, 'config', 'agents.yaml'))
        self.tasks_config = load_config(os.path.join(current_dir, 'config', 'tasks.yaml'))

    def researcher(self):
        return Agent(
            role=self.agents_config['researcher']['role'],
            goal=self.agents_config['researcher']['goal'],
            backstory=self.agents_config['researcher']['backstory'],
            verbose=True,
            tools=[SerperDevTool()]
        )

    def analyst(self):
        return Agent(
            role=self.agents_config['analyst']['role'],
            goal=self.agents_config['analyst']['goal'],
            backstory=self.agents_config['analyst']['backstory'],
            verbose=True
        )

    def research_task(self):
        return Task(
            description=self.tasks_config['research_task']['description'],
            expected_output=self.tasks_config['research_task']['expected_output'],
        )

    def analysis_task(self):
        return Task(
            description=self.tasks_config['analysis_task']['description'],
            expected_output=self.tasks_config['analysis_task']['expected_output'],
        )

    def run(self, company_name):
        inputs = {'company': company_name}
        
        # Instantiate agents
        researcher_agent = self.researcher()
        analyst_agent = self.analyst()
        
        # Instantiate tasks
        research_t = self.research_task()
        research_t.agent = researcher_agent
        
        analysis_t = self.analysis_task()
        analysis_t.agent = analyst_agent
        
        # Create Crew
        crew = Crew(
            agents=[researcher_agent, analyst_agent],
            tasks=[research_t, analysis_t],
            process=Process.sequential,
            verbose=True,
        )

        result = crew.kickoff(inputs=inputs)
        return result
