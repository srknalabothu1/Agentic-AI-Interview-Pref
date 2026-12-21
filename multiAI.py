import asyncio
import time

async def jira_mcp():
    await asyncio.sleep(2)
    return "Jira requirements"

async def figma_mcp():
    await asyncio.sleep(3)
    return "Figma mcp"

async def git_mcp():
    await asyncio.sleep(4)
    return "Git mcp"

async def main():
    start=time.perf_counter()

    results= await asyncio.gather(
        jira_mcp(),
        figma_mcp(),
        git_mcp(),
        return_exceptions=True
    )
    print(results)

    print(time.perf_counter()-start)

asyncio.run(main())


#What happens if you have 1,000 tool calls?

#I would introduce bounded concurrency using an asyncio semaphore.
import asyncio

semaphore = asyncio.Semaphore(10)


async def execute_tool(tool):

    async with semaphore:

        return await asyncio.wait_for(
            tool(),
            timeout=10
        )
    #This limits concurrent execution to ten operations and protects downstream services from excessive requests.