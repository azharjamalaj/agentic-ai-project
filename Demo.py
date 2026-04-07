import asyncio
from autogen_ext.models.ollama import OllamaChatCompletionClient

from autogen_core.models import UserMessage


async def main():
    try:
        ollama_model_client = OllamaChatCompletionClient(
            model="llama3.2",  # Make sure this matches `ollama list`
            host="http://localhost:11434"  # Explicit host (optional but recommended)
        )

        response = await ollama_model_client.create(
            [UserMessage(content="What is the capital of Taiwan?", source="user")]
        )
        print(response.content)

    except Exception as e:
        if "not found" in str(e).lower():
            print("ERROR: Model not found. Run 'ollama pull llama3.2' first.")
        else:
            print(f"Error: {e}")


if __name__ == "__main__":
    asyncio.run(main())
