from crewai import Agent, Task, Crew
from langchain_openai import ChatOpenAI

print("🏢 Starting the Virtual Software Agency...")

# 1. Connect to your Local Brain (LM Studio)
# MAKE SURE LM STUDIO IS RUNNING THE LOCAL SERVER ON PORT 1234!
llm = ChatOpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio",
    model="local-model", # LM Studio ignores this, but CrewAI requires it to be filled
    temperature=0.7
)

# 2. Hire the Agents
developer = Agent(
    role='Senior Python Developer',
    goal='Write clean, efficient, and well-documented Python code.',
    backstory='You are an elite software engineer. You solve problems with elegant Python code. You do not write explanations, only code.',
    verbose=True,
    allow_delegation=False,
    llm=llm
)

qa_engineer = Agent(
    role='Lead QA Engineer',
    goal='Review Python code for bugs, logic errors, and add professional comments.',
    backstory='You have a sharp eye for bugs. You take code written by developers, fix any mistakes, and ensure it is ready for production.',
    verbose=True,
    allow_delegation=False,
    llm=llm
)

# 3. Give them Tasks
task_1 = Task(
    description='Write a Python function named `calculate_fibonacci` that takes an integer `n` and returns the nth Fibonacci number. Keep it highly optimized.',
    expected_output='A raw Python script containing only the optimized function.',
    agent=developer
)

task_2 = Task(
    description='Take the code written by the Senior Python Developer. Review it, add professional docstrings, and write one test case at the bottom to prove it works.',
    expected_output='The final, reviewed Python code with docstrings and a test case.',
    agent=qa_engineer
)

# 4. Form the Crew and Start Work
crew = Crew(
    agents=[developer, qa_engineer],
    tasks=[task_1, task_2],
    verbose=True
)

print("\n🚀 Kicking off the workflow. Watch them talk to each other!\n")
result = crew.kickoff()

print("\n================================================")
print("🏆 FINAL DELIVERABLE FROM THE AGENCY:")
print("================================================")
print(result)