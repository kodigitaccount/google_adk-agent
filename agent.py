from google.adk.agents import LlmAgent

root_agent = LlmAgent(
    name="root_agent",
    model="gemini-2.5-flash",
    description="My first AI assistant",
    instruction="You are a helpful AI assistant. Answer every question."
)

