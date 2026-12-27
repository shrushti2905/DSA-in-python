import asyncio

async def task1():
    for i in range(5):
        print("Task 1")
        await asyncio.sleep(1)

async def task2():
    for i in range(5):
        print("Task 2")
        await asyncio.sleep(1)

async def main():
    await asyncio.gather(task1(), task2())

asyncio.run(main())