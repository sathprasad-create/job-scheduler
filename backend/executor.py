"""
executor.py
Runs jobs concurrently using threads to simulate a scheduler.
- Random delay: simulates work
- Random failure: exercises exception handling
"""

import random
import threading
import time
from datetime import datetime
from typing import List

from errors import JobExecutionError
from models import Job


class Executor:
    def __init__(self, jobs: List[Job]) -> None:
        self.jobs = jobs

    def _ts(self) -> str:
        return datetime.now().strftime("%H:%M:%S")

    def run_job(self, job: Job) -> None:
        try:
            job.start()
            print(f"[{self._ts()}] Executing job {job.job_id} ({job.description})...")
            time.sleep(random.uniform(1, 3))

            if random.random() < 0.2:  # ~20% simulated failure
                raise JobExecutionError(job.job_id)

            job.execute()
            print(f"[{self._ts()}] Completed job {job.job_id}.")
        except JobExecutionError as e:
            print(f"[{self._ts()}] Error in job {e.job_id}: {e}")
            job.log(f"failed: {e}")
        finally:
            job.end()

    def run(self) -> None:
        threads: List[threading.Thread] = []
        for job in self.jobs:
            t = threading.Thread(target=self.run_job, args=(job,))
            threads.append(t)
            t.start()

        for t in threads:
            t.join()