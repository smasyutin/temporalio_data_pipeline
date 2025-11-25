import asyncio
from datetime import timedelta

from temporalio.client import (
    Client,
    Schedule,
    ScheduleActionStartWorkflow,
    ScheduleIntervalSpec,
    ScheduleSpec,
)

from activity import TASK_QUEUE_NAME
from my_workflow import TemporalCommunityWorkflow

SCHEDULE_NAME = "top-stories-every-1-minutes"


async def main():
    client = await Client.connect("localhost:7233")
    await client.create_schedule(
        SCHEDULE_NAME,
        Schedule(
            action=ScheduleActionStartWorkflow(
                TemporalCommunityWorkflow.run,
                id="temporal-community-workflow",
                task_queue=TASK_QUEUE_NAME,
            ),
            spec=ScheduleSpec(
                intervals=[ScheduleIntervalSpec(every=timedelta(minutes=1))]
            ),
        ),
    )


if __name__ == "__main__":
    asyncio.run(main())
