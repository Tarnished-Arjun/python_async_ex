import asyncio
import aiohttp
import time

API_URL = "https://jsonplaceholder.typicode.com/posts"


async def fetch_post(session, post_id):

    print(f"Fetching post {post_id}...")

    async with session.get(f"{API_URL}/{post_id}") as response:

        data = await response.json()

        print(f"Finished post {post_id}")

        return data


async def main():

    start = time.perf_counter()

    async with aiohttp.ClientSession() as session:

        tasks = [

            fetch_post(session, 1),
            fetch_post(session, 2),
            fetch_post(session, 3),
            fetch_post(session, 4),
            fetch_post(session, 5)

        ]

        results = await asyncio.gather(*tasks)

        print("\nRESULTS:\n")

        for result in results:

            print(result["title"])

    elapsed = time.perf_counter() - start

    print(f"\nCompleted in {elapsed:.2f} seconds")


asyncio.run(main())