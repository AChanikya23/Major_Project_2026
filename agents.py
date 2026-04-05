from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 1. Configure Local LLM
# Using the fast laptop model
llm = ChatOllama(model="llama3.2:3b")

# 2. Base Agent Class
class Agent:
    def __init__(self, role, system_prompt):
        self.role = role
        # We updated the prompt to explicitly look at Chat History
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("user", "Current Task: {task}\n\nConversation History & Feedback:\n{context}")
        ])
        self.chain = self.prompt | llm | StrOutputParser()

    def execute(self, task, context="None"):
        try:
            # We don't print to terminal anymore to keep it clean
            response = self.chain.invoke({"task": task, "context": context})
            return response
        except Exception as e:
            return f"Error: {e}"

# 3. Agent Definitions
# We tweaked the prompts to be more conversational and responsive to feedback
Researcher = Agent("Researcher", 
    "You are a Senior Researcher. Analyze the request and conversation history. "
    "If the user is giving feedback (e.g., 'make it shorter'), use existing knowledge. "
    "If it's a new topic, gather comprehensive info. Output key facts.")

Evaluator = Agent("Evaluator", 
    "You are a Critical Evaluator. Review the research. "
    "Ensure it adheres to the user's latest feedback in the history. "
    "Identify gaps or tone issues.")

Synthesizer = Agent("Synthesizer", 
    "You are a Lead Synthesizer. detailed and structured "
    "incorporate the feedback from the history (e.g., if user asked for a specific format, use it).")