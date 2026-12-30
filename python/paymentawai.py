import asyncio
async def payment1():
    print("product selected ")
    await asyncio.sleep(1)
    

async def payment2():
    await asyncio.sleep(4)
    print("order placed")

async def payment3():
    print("payment started ")
    await asyncio.sleep(2)
    print("payment done")

async def execute_task():
    await asyncio.gather(payment2(),payment1(),payment3())

asyncio.run(execute_task())