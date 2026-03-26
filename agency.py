from crewai import Agent, Task, Crew, LLM

print("🏢 Welcome to the Virtual Software Agency!")

print("-" * 50)
user_request = input("👨‍💻 Client (You): What Python script would you like us to build today?\n> ")
print("-" * 50)
print(f"📥 Received request: '{user_request}'. Alerting the team...")

# 1. Connect to your Local Brain
my_llm = LLM(
    model="openai/local-model", 
    base_url="http://localhost:1234/v1",
    api_key="lm-studio",
    temperature=0.4 # Lowered temperature so it is less "creative" and more logical
)

# 2. Hire the Agents (WITH STRICT GUARDRAILS)
developer = Agent(
    role='Senior Python Developer',
    goal='Write clean, self-contained Python code that executes perfectly on the first try.',
    backstory='''You are an elite software engineer. 
    CRITICAL RULES:
    1. You NEVER use external assets (no .png, .jpg, .mp3, or external fonts).
    2. If building a UI or game, you ONLY use built-in drawing functions (e.g., pygame.draw.rect, standard tkinter shapes).
    3. Your code must be a single, self-contained script that runs without throwing FileNotFoundError.''',
    verbose=True,
    allow_delegation=False,
    llm=my_llm
)

qa_engineer = Agent(
    role='Lead QA Engineer',
    goal='Ensure the code matches the user request and format it perfectly.',
    backstory='You review code. You ensure no external files are referenced. You add docstrings and output the final raw Python code.',
    verbose=True,
    allow_delegation=False,
    llm=my_llm
)

# 3. Give them Dynamic Tasks
task_1 = Task(
    description=f'''Write a Python script specifically for this request: "{user_request}". 
    Remember your rules: NO external images or sounds. Use only basic colored shapes.''',
    expected_output='A raw Python script containing only the code.',
    agent=developer
)

task_2 = Task(
    description='Review the Developer\'s code. Make sure it actually fulfills the user request. Add docstrings, ensure it runs standalone, and output the final file.',
    expected_output='The final, reviewed Python code.',
    agent=qa_engineer,
    output_file='agency_output.py'
)

# 4. Form the Crew and Start Work
crew = Crew(
    agents=[developer, qa_engineer],
    tasks=[task_1, task_2],
    verbose=True
)

print("\n🚀 Kicking off the workflow. The agents are constrained and working on your request!\n")
result = crew.kickoff()

print("\n================================================")
print("✅ WORK COMPLETE! Check your folder for 'agency_output.py'")
print("================================================")