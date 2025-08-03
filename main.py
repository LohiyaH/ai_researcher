# main.py

import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool, FileWriterTool

# Load environment variables from the .env file
load_dotenv()

# --- 1. SET UP API KEYS AND TOOLS ---

# Get API keys from environment variables and perform a quick check
serper_api_key = os.getenv("SERPER_API_KEY")
gemini_api_key = os.getenv("GEMINI_API_KEY")

if not serper_api_key:
    raise ValueError("SERPER_API_KEY not found in .env file. Please add it.")
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file. Please add it.")

# Set the environment variable required by LiteLLM
os.environ["GOOGLE_API_KEY"] = gemini_api_key

# Define the Gemini model to use via LiteLLM (direct model string)
gemini_model = "gemini/gemini-1.5-flash"  # or "gemini/gemini-1.5-pro" for better quality

# Instantiate the tools
serper_search_tool = SerperDevTool()
file_writer_tool = FileWriterTool(write_mode='w')

# --- ASK USER FOR TOPIC ---
user_topic = input("🔍 What topic do you want to research? ").strip()

if not user_topic:
    raise ValueError("You must enter a topic to research.")

# --- 2. DEFINE THE AGENTS ---

researcher = Agent(
    role='Senior Research Analyst',
    goal=f'Discover and summarize the latest insights on "{user_topic}"',
    backstory="""You are a seasoned research analyst with a knack for identifying emerging trends
    in technology and other domains. You are an expert at filtering out noise to find truly significant developments.""",
    verbose=True,
    allow_delegation=False,
    tools=[serper_search_tool],
    llm=gemini_model
)

writer = Agent(
    role='Professional Content Writer',
    goal='Draft a comprehensive, well-structured, and clean article based on a research summary.',
    backstory="""You are an award-winning content writer. You excel at turning complex topics into engaging,
    well-structured articles for a wide audience. You always produce clean markdown files.""",
    verbose=True,
    allow_delegation=False,
    tools=[file_writer_tool],
    llm=gemini_model
)

# --- 3. DEFINE THE TASKS ---

research_task = Task(
    description=f"""Conduct a thorough search on the topic: "{user_topic}".
    Look for the most relevant and recent findings, explanations, or developments.
    Summarize the results in a clean, bulleted list, citing source URLs for each point.""",
    agent=researcher,
    expected_output="A comprehensive bulleted list of key points, each with a short explanation and source URL."
)

writing_task = Task(
    description=f"""Using the summary provided by the researcher, write a complete, professional,
    and engaging blog post on "{user_topic}". The article should be at least 800 words and include an
    introduction, several body paragraphs with subheadings, and a concluding summary.

    Save the article to a markdown file named 'research_on_{user_topic.lower().replace(" ", "_")}.md'
    using the FileWriterTool.""",
    agent=writer,
    expected_output="A well-structured, 800+ word professional blog post in markdown format."
)

# --- 4. CREATE AND KICKOFF THE CREW ---

research_crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, writing_task],
    process=Process.sequential,
    verbose=True
)

# Start the crew's work
print("\n### Research Crew Kickoff ###")
result = research_crew.kickoff()

print("\n\n#################################################################")
print("### FINAL OUTPUT ###")
print(result)
