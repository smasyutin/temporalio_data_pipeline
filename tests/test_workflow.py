import uuid
import pytest

from temporalio.testing import WorkflowEnvironment
from temporalio.worker import Worker

from activity import top_posts, topic_ids
from my_workflow import TemporalCommunityWorkflow


@pytest.mark.asyncio
async def test_workflow():
    test_queue = str(uuid.uuid4())

    async with await WorkflowEnvironment.start_time_skipping() as env:
        async with Worker(
            env.client,
            task_queue=test_queue,
            workflows=[TemporalCommunityWorkflow],
            activities=[topic_ids, top_posts],
        ):
            news = await env.client.execute_workflow(
                TemporalCommunityWorkflow.run,
                id=f"dontcare_{uuid.uuid4()}",
                task_queue=test_queue,
            )

            assert len(news) == 10
