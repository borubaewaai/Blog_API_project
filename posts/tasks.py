import logging

from celery import shared_task

logger = logging.getLogger(__name__)


@shared_task
def log_periodic_message():
    logger.info("Celery Beat: периодическая задача выполнена")