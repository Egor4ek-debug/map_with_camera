from celery import Celery

from app import celery_config

celery = Celery("worker")
celery.config_from_object(celery_config)

import app.tasks.video
