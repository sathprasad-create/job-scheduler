"""
models.py
Defines the Job hierarchy (parent + child classes).
Polymorphism: each subclass implements its own execute().
"""

import random 
import time

from errors import JobExecutionError
from datetime import datetime
from typing import List, Optional


class Job:
    """Parent/base class shared by all job types."""

    def __init__(self, job_id: int, description: str) -> None:
        self.job_id = job_id
        self.description = description
        self.status = "pending"
        self.__logs: List[str] = []
        self.started_at: Optional[float] = None
        self.ended_at: Optional[float] = None
        self.log("created")

    def execute(self) -> None:
        """Must be overridden by subclasses."""
        raise NotImplementedError("Each job must implement its own execution logic.")

    def log(self, message: str) -> None:
        """Add a log entry with a timestamp."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.__logs.append(f"[{timestamp}] {message}")

    def get_logs(self) -> List[str]:
        """Return a copy of the logs."""
        return self.__logs.copy()

    def start(self) -> None:
        self.started_at = time.perf_counter()
        self.log("started")

    def end(self) -> None:
        self.ended_at = time.perf_counter()
        self.log(f"ended after {self.duration():.2f} seconds")

    def duration(self) -> Optional[float]:
        """Return the duration in seconds, or None if not completed."""
        if self.started_at is None or self.ended_at is None:
            return None
        return self.ended_at - self.started_at

    def mark_done(self) -> None:
        self.status = "completed"
        self.log("completed")

    def __repr__(self) -> str:
        return f"<Job id={self.job_id} status={self.status} desc='{self.description}'>"


class EmailJob(Job):
    """Child class: sends an email."""

    def __init__(self, job_id: int, recipient: str) -> None:
        # super() calls the parent constructor (DRY)
        super().__init__(job_id, f"Send email to {recipient}")
        self.recipient = recipient

    def execute(self) -> None:
        print(f"Sending email to {self.recipient}...")
        self.mark_done()


class DataProcessingJob(Job):
    """Child class: processes a dataset."""

    def __init__(self, job_id: int, dataset: str) -> None:
        super().__init__(job_id, f"Process dataset {dataset}")
        self.dataset = dataset

    def execute(self) -> None:
        print(f"Processing dataset {self.dataset}...")
        self.mark_done()


class PriorityJob(Job):
    """Child class: a job with a priority (1 = highest)."""

    def __init__(self, job_id: int, description: str, priority: int = 3) -> None:
        super().__init__(job_id, description)
        if not 1 <= priority <= 5:
            raise ValueError("priority must be between 1 (highest) and 5 (lowest)")
        self.priority = priority

    def execute(self) -> None:
        print(f"[P{self.priority}] Running priority job: {self.description}...")
        self.mark_done()

    def __repr__(self) -> str:
        return f"<PriorityJob id={self.job_id} p={self.priority} status={self.status}>"


class RetryableJob(Job):
    """Child class: retries its work up to max_attempts times before giving up."""

    def __init__(self, job_id: int, description: str, max_attempts: int = 3,
                 fail_rate: float = 0.5) -> None:
        super().__init__(job_id, description)
        self.max_attempts = max_attempts
        self.fail_rate = fail_rate
        self.attempts = 0

    def _try_once(self) -> None:
        """Simulates work that sometimes fails (e.g. a flaky network call)."""
        if random.random() < self.fail_rate:
            raise JobExecutionError(self.job_id, "temporary failure")

    def execute(self) -> None:
        for attempt in range(1, self.max_attempts + 1):        
            self.attempts = attempt
            try:
                self._try_once()
                print(f"Retryable job {self.job_id} succeeded on attempt {attempt}")
                self.mark_done()
                return                                   
            except JobExecutionError as e:
                self.log(f"attempt {attempt} failed: {e}")
                time.sleep(0.2 * attempt)              # wait a little longer each time
        raise JobExecutionError(self.job_id, f"gave up after {self.max_attempts} attempts")   