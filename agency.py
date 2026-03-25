from crewai import Agent, Task, Crew, LLM

print("🏢 Starting the Virtual Software Agency...")

# 1. Connect to your Local Brain (LM Studio)
my_llm = LLM(
    model="openai/local-model", 
    base_url="http://localhost:1234/v1",
    api_key="lm-studio",
    temperature=0.7
)

# 2. Hire the Agents
developer = Agent(
    role='Senior Python Developer',
    goal='Write clean, efficient, and well-documented Python code.',
    backstory='You are an elite software engineer. You solve problems with elegant Python code. You do not write explanations, only code.',
    verbose=True,
    allow_delegation=False,
    llm=my_llm
)

qa_engineer = Agent(
    role='Lead QA Engineer',
    goal='Review Python code for bugs, logic errors, and add professional comments.',
    backstory='You have a sharp eye for bugs. You take code written by developers, fix any mistakes, and ensure it is ready for production.',
    verbose=True,
    allow_delegation=False,
    llm=my_llm
)

# 3. Give them Tasks
task_1 = Task(
    description='Write a Python function named `calculate_fibonacci` that takes an integer `n` and returns the nth Fibonacci number. Keep it highly optimized.',
    expected_output='A raw Python script containing only the optimized function.',
    agent=developer
)

task_2 = Task(
    description='Take the code written by the Senior Python Developer. Review it, add professional docstrings, and write a simple print statement at the bottom testing the function with n=10.',
    expected_output='The final, reviewed Python code with docstrings and a test print statement.',
    agent=qa_engineer,
    output_file='fibonacci.py' # <--- THE MAGIC LINE!
)

# 4. Form the Crew and Start Work
crew = Crew(
    agents=[developer, qa_engineer],
    tasks=[task_1, task_2],
    verbose=True
)

print("\n🚀 Kicking off the workflow. The final code will be saved to your folder!\n")
result = crew.kickoff()

print("\n================================================")
print("✅ WORK COMPLETE! Check your folder for 'fibonacci.py'")
print("================================================")