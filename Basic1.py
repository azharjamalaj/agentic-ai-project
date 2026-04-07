import asyncio

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_core.models import UserMessage
from autogen_ext.models.ollama import OllamaChatCompletionClient

async def main():
    ollama_model_client = OllamaChatCompletionClient(
        model="llama3.2",  # Make sure this matches `ollama list`
        host="http://localhost:11434"  # Explicit host (optional but recommended)
    )
    agent1=AssistantAgent(name="AgentVinod", model_client=ollama_model_client)
    await Console(agent1.run_stream(task="List me highest IMDB rating movies in the Bollywood"))
    await ollama_model_client.close()


if __name__ == "__main__":
    asyncio.run(main())
