"""
app.py
Build a few jobs, register them, run them, print a summary.
"""

from executor import Executor
from models import DataProcessingJob, EmailJob, PriorityJob
from task_manager import TaskManager


def build_jobs():
    return [
        EmailJob(1, "user@example.com"),
        DataProcessingJob(2, "dataset_A"),
        EmailJob(3, "admin@example.com"),
        DataProcessingJob(4, "dataset_B"),
        PriorityJob(5, "Security alert", priority=1),
        PriorityJob(6, "Weekly report", priority=5),
    ]


def by_priority(job):
    """Sort key: PriorityJobs by their priority; other jobs default to 3."""
    return getattr(job, "priority", 3)


if __name__ == "__main__":
    jobs = sorted(build_jobs(), key=by_priority)

    manager = TaskManager()
    for job in jobs:
        manager.add_job(job)  # all start as 'pending'

    Executor(jobs).run()

    print("\n=== SUMMARY ===")
    print(f"Pending:   {len(manager.get_jobs_by_status('pending'))}")
    print(f"Completed: {len(manager.get_jobs_by_status('completed'))}")

    print("\n=== JOB LOGS ===")
    for job in jobs:
        print(f"Job {job.job_id}:")
        for entry in job.get_logs():
            print(f"  {entry}")
