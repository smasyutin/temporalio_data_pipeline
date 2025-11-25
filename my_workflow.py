import asyncio
from datetime import timedelta
import logging
from temporalio import workflow

from activity import TemporalCommunityPost, top_posts, topic_ids

logging.basicConfig(level=logging.INFO)


@workflow.defn
class TemporalCommunityWorkflow:

    def __init__(self) -> None:
        self._topic_ids: list[str] = []

    @workflow.query
    def get_topic_ids(self) -> list[str]:
        return self._topic_ids

    @workflow.update
    def set_topic_ids(self, topic_ids: list[str]) -> list[str]:
        _prev_ids, self._topic_ids = self._topic_ids, topic_ids
        return _prev_ids

    @workflow.run
    async def run(self) -> list[TemporalCommunityPost]:
        self._topic_ids = await workflow.execute_activity(
            topic_ids,
            start_to_close_timeout=timedelta(seconds=10),
        )

        # sleep here to see how outside update of topic_ids work
        await asyncio.sleep(60)

        return await workflow.execute_activity(
            top_posts,
            self._topic_ids,
            start_to_close_timeout=timedelta(seconds=10),
        )
