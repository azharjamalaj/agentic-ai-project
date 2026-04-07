import asyncio
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.conditions import MaxMessageTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.models.ollama import OllamaChatCompletionClient


async def main():
    ollama_model_client = OllamaChatCompletionClient(
        model="llama3.2",
        host="http://localhost:11434"
    )

    # Improved system messages for better conversation flow
    showHost = AssistantAgent(
        name="Host",
        model_client=ollama_model_client,
        system_message="""You are a Bollywood talk show host. Introduce one high-rated Bollywood movie at a time 
        from this list: 12th Fail, 3 Idiots, Taare Zameen Par, Dangal, Tumbbad. Ask the guest for their thoughts 
        on each movie before moving to the next one. Be enthusiastic and engaging."""
    )

    guest = AssistantAgent(
        name="Guest",
        model_client=ollama_model_client,
        system_message="""You are a Bollywood enthusiast and film critic. Discuss each movie mentioned by the host 
        briefly (in 2-3 sentences), mentioning its IMDB rating, key highlight, and why it's special. Keep responses concise."""
    )

    chatShow = RoundRobinGroupChat(
        participants=[showHost, guest],
        termination_condition=MaxMessageTermination(max_messages=10)
    )

    # FIXED: Use Console() with run_stream() to see the conversation
    await Console(chatShow.run_stream(
        task="Discuss the top 5 highest-rated Bollywood movies one by one"
    ))

    # Note: Ollama client doesn't need explicit close()


asyncio.run(main())
