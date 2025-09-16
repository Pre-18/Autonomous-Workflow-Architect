"""
Main entry for CrewAI agent orchestration in Autonomous Workflow Architect (AWA).
"""
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from crewai import Crew, Agent
# Load Gemini API key from .env
import os
from dotenv import load_dotenv
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


# Placeholder for agent definitions and workflow orchestration
from agents.product_planner import ProductPlannerAgent
from agents.system_designer import SystemDesignerAgent
from agents.code_engineer import CodeEngineerAgent
from agents.qa_agent import QAAgent
from agents.devops_agent import DevOpsAgent
from agents.docs_agent import DocsAgent

def main():
    # Initialize Crew and agents here
    import sys
    product_idea = sys.argv[1] if len(sys.argv) > 1 else "expense tracker with team sharing"
    if not GEMINI_API_KEY or GEMINI_API_KEY.strip() == "":
        print("ERROR: GEMINI_API_KEY is missing or empty. Set it in your .env file.", flush=True)
        return
    # Shared memory object for persistent state
    memory = {
        'product_idea': product_idea,
        'requirements': None,
        'system_design': None,
        'code': None,
        'test_results': None,
        'deployment': None,
        'documentation': None
    }

    planner = ProductPlannerAgent()
    designer = SystemDesignerAgent()
    engineer = CodeEngineerAgent()
    qa = QAAgent()
    devops = DevOpsAgent()
    docs = DocsAgent()

    # Each agent reads/writes to shared memory
    memory['requirements'] = planner.plan(memory['product_idea'])
    print("ProductPlannerAgent completed", flush=True)

    memory['system_design'] = designer.design(memory['requirements'])
    print("SystemDesignerAgent completed", flush=True)

    memory['code'] = engineer.generate_code(memory['system_design'])
    print("CodeEngineerAgent completed", flush=True)

    memory['test_results'] = qa.test(memory['code'])
    print("QAAgent completed", flush=True)

    memory['deployment'] = devops.deploy(memory['code'])
    print("DevOpsAgent completed", flush=True)

    memory['documentation'] = docs.document(memory['system_design'])
    print("DocsAgent completed", flush=True)

    # Print the full memory for inspection
    for k, v in memory.items():
        print(f"{k}:\n{v}\n", flush=True)
    print("AWA workflow completed", flush=True)

if __name__ == "__main__":
    main()
