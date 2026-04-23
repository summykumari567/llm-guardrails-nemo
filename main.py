from nemoguardrails import RailsConfig, LLMRails
import asyncio

# Load config
config = RailsConfig.from_path("./config")
rails = LLMRails(config)

# Safe generation with guardrails
async def safe_generate(user_message: str) -> str:
    response = await rails.generate_async(
        messages=[
            {"role": "user", "content": user_message}
        ]
    )
    return response["content"]


# Run example
if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        reply = asyncio.run(safe_generate(user_input))
        print("Bot:", reply)