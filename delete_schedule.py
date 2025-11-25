import asyncio

from temporalio.client import Client

from schedule_workflow import SCHEDULE_NAME


async def main():
    client = await Client.connect("localhost:7233")
    handle = client.get_schedule_handle(
        SCHEDULE_NAME,
    )

    await handle.delete()


if __name__ == "__main__":
    asyncio.run(main())
