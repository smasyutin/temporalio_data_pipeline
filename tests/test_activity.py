import pytest

from activity import top_posts, topic_ids


@pytest.mark.asyncio
async def test_post_ids():
    t = await topic_ids()
    assert t


@pytest.mark.asyncio
async def test_top_posts():
    ts = await topic_ids()
    top_n = 3
    p = await top_posts(ts, top_n)
    assert len(p) <= top_n
