"""
app.py
Build a few jobs, register them, run them, print a summary.
"""

from executor import Executor
from models import DataProcessingJob, EmailJob
from task_manager import TaskManager


def build_jobs():
    return [
        EmailJob(1, "user@example.com"),
        DataProcessingJob(2, "dataset_A"),
        EmailJob(3, "admin@example.com"),
        DataProcessingJob(4, "dataset_B"),
    ]


if __name__ == "__main__":
    jobs = build_jobs()

    manager = TaskManager()
    for job in jobs:
        manager.add_job(job)  # all start as 'pending'

    Executor(jobs).run()

    print("\n=== SUMMARY ===")
    print(f"Pending:   {len(manager.get_jobs_by_status('pending'))}")
    print(f"Completed: {len(manager.get_jobs_by_status('completed'))}")