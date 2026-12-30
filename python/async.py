import asyncio
async def task1():
    print("Task 1 Started !")
    await asyncio.sleep(3)
    print("task 1 completed ")

asyncio.run(task1())