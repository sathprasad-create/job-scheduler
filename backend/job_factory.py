"""
job_factory.py
Factory: creates the right Job subclass from a type name, so callers
never need to know the concrete classes.
"""

from models import DataProcessingJob, EmailJob, Job, PriorityJob, RetryableJob


class JobFactory:
    _registry = {
        "email": EmailJob,
        "data": DataProcessingJob,
        "priority": PriorityJob,
        "retryable": RetryableJob,
    }

    @classmethod
    def create(cls, job_type: str, **settings) -> Job:
        job_class = cls._registry.get(job_type)
        if job_class is None:
            raise ValueError(f"Unknown job type: {job_type}")
        return job_class(**settings)
