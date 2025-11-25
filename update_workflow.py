import asyncio

from temporalio.client import Client

from my_workflow import TemporalCommunityWorkflow


async def main():
    client = await Client.connect("localhost:7233")

    workflow_handle = client.get_workflow_handle(
        workflow_id="temporal-community-workflow"
    )

    topic_ids = await workflow_handle.query(TemporalCommunityWorkflow.get_topic_ids)
    print("Topics:", topic_ids)

    if topic_ids:
        await workflow_handle.execute_update(
            TemporalCommunityWorkflow.set_topic_ids,
            topic_ids[1:],
        )


if __name__ == "__main__":
    asyncio.run(main())
