This assignment implements a tool-using AI agent.

The system separates logic into:
- Tool definitions (toolset.py)
- Agent decision logic (agent_brain.py)

The agent selects appropriate tools based on user input and executes them.

Supported tools:
- Calculator
- Weather (mocked)
- Text summarizer

Pipeline:
Input → Tool Selection → Tool Execution → Output