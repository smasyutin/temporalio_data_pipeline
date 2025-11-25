import asyncio

from temporalio.client import Client
from temporalio.worker import Worker

from activity import TASK_QUEUE_NAME, top_posts, topic_ids
from my_workflow import TemporalCommunityWorkflow


async def main():
    client = await Client.connect("localhost:7233")
    worker = Worker(
        client,
        task_queue=TASK_QUEUE_NAME,
        workflows=[TemporalCommunityWorkflow],
        activities=[top_posts, topic_ids],
    )
    await worker.run()


if __name__ == "__main__":
    asyncio.run(main())
