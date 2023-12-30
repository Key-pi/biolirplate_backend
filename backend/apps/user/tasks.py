from django.utils import timezone

from celery_conf import celery_app


@celery_app.task()
def task_example():
    pass