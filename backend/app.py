"""
app.py
Build a few jobs, register them, run them, print a summary.
"""

from executor import Executor
from job_factory import JobFactory
from task_manager import TaskManager


JOB_CONFIG = [
    {"type": "email", "job_id": 1, "recipient": "user@example.com"},
    {"type": "data", "job_id": 2, "dataset": "dataset_A"},
    {"type": "email", "job_id": 3, "recipient": "admin@example.com"},
    {"type": "data", "job_id": 4, "dataset": "dataset_B"},
    {"type": "priority", "job_id": 5, "description": "Security alert", "priority": 1},
    {"type": "priority", "job_id": 6, "description": "Weekly report", "priority": 5},
    {"type": "retryable", "job_id": 7, "description": "Retryable task", "max_attempts": 3, "fail_rate": 0.5},  
]


def build_jobs():
    jobs = []
    for config in JOB_CONFIG:
        settings = dict(config)                       
        job_type = settings.pop("type")                
        jobs.append(JobFactory.create(job_type, **settings))  
    return jobs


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
        print(f"Job {job.job_id} ({job.status}, {job.duration():.2f}s):")
        for entry in job.get_logs():
            print(f"  {entry}")
