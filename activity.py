import asyncio


from dataclasses import dataclass
import aiohttp
from temporalio import activity

TASK_QUEUE_NAME = "temporal-community-task-queue"


@dataclass
class TemporalCommunityPost:
    title: str
    url: str
    views: int


@activity.defn
async def topic_ids() -> list[str]:
    async with aiohttp.ClientSession() as session:
        async with session.get("https://community.temporal.io/latest.json") as r:
            if int(r.status) != 200:
                raise RuntimeError(f"status {r.status}")

            topics = await r.json()

    return [str(t["id"]) for t in topics["topic_list"]["topics"]]


@activity.defn
async def top_posts(
    topic_ids: list[str], top_n: int = 10
) -> list[TemporalCommunityPost]:
    async def _topic_top_post(
        session: aiohttp.ClientSession,
        topic_id: str,
    ) -> TemporalCommunityPost:
        async with session.get(f"https://community.temporal.io/t/{topic_id}.json") as r:
            if int(r.status) != 200:
                raise RuntimeError(f"status {r.status}")

            post = await r.json()
            return TemporalCommunityPost(
                post["title"],
                f"https://community.temporal.io/t/{post['slug']}/{topic_id}",
                post["views"],
            )

    async with aiohttp.ClientSession() as session:
        topics = await asyncio.gather(
            *[
                _topic_top_post(
                    session,
                    topic_id,
                )
                for topic_id in topic_ids
            ],
            return_exceptions=True,
        )

        return sorted(
            [t for t in topics if isinstance(t, TemporalCommunityPost)],
            key=lambda x: -x.views,
        )[:top_n]
