"""Orchestrator: runs the five-agent pipeline in order."""
import runpy, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
AGENTS = ["agent_research", "agent_courses", "agent_architectures", "agent_web", "agent_qa"]

for name in AGENTS:
    print(f"=== {name} ===")
    runpy.run_path(os.path.join(HERE, name + ".py"), run_name="__main__")
print("=== pipeline complete ===")
