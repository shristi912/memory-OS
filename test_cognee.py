import asyncio
from dotenv import load_dotenv

import cognee

load_dotenv()

async def main():
    await cognee.forget(everything=True)

    await cognee.remember("My name is Chesta.",self_improvement=False)

    results = await cognee.recall(
        query_text="What is my name?"
    )

    for result in results:
        print(result.text)

if __name__ == "__main__":
    asyncio.run(main())