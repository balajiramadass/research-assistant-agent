from shared.logger import StepLogger
from shared.agent_loop import run_agent
from research_assistant.tools import TOOL_SCHEMAS, TOOL_FUNCTIONS

SYSTEM=("You are a research assistant. Search the  web, read pages when needed,"
        "then write a short answe and list the URLs you used as sources."
        "Do not invent facts: only use what tool returned")

logger = StepLogger()

answer= run_agent("what is LangGraph amd who maintains it?", SYSTEM, TOOL_SCHEMAS, TOOL_FUNCTIONS, logger)

for e in logger.get_events():
  print(e["timestamp"], e["stage"], "-", e["detail"])
print("\n FINAL ANSWER:\n", answer)
