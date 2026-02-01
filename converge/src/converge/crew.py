from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

@CrewBase
class MigrationTeam():
    """SAS to PySpark Migration Team crew"""

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    @agent
    def sas_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['sas_analyst'],
            verbose=True,
        )

    @agent
    def migration_architect(self) -> Agent:
        return Agent(
            config=self.agents_config['migration_architect'],
            verbose=True,
        )

    @agent
    def databricks_engineer(self) -> Agent:
        return Agent(
            config=self.agents_config['databricks_engineer'],
            verbose=True,
            allow_code_execution=True,
            code_execution_mode="safe",
            max_execution_time=500, 
            max_retry_limit=3 
        )
    
    @agent
    def qa_validation_engineer(self) -> Agent:
        return Agent(
            config=self.agents_config['qa_validation_engineer'],
            verbose=True,
            allow_code_execution=True,
            code_execution_mode="safe",
            max_execution_time=500, 
            max_retry_limit=3 
        )

    @task
    def sas_analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config['sas_analysis_task']
        )

    @task
    def migration_design_task(self) -> Task:
        return Task(
            config=self.tasks_config['migration_design_task']
        )

    @task
    def databricks_implementation_task(self) -> Task:
        return Task(
            config=self.tasks_config['databricks_implementation_task']
        )

    @task
    def validation_task(self) -> Task:
        return Task(
            config=self.tasks_config['validation_task']
        )   

    @crew
    def crew(self) -> Crew:
        """Creates the migration crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )