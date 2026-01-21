"""Конфигурация логгера."""

import logging
import os
from common import settings


def setup_logger():
    """
    Настраивает и возвращает логгер.

    Returns:
        logging.Logger: Настроенный логгер
    """
    # Создаем директорию для логов если её нет
    log_dir = os.path.dirname(settings.LOG_FILE)
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    # Настраиваем логгер
    logger = logging.getLogger('url_shortener')
    logger.setLevel(getattr(logging, settings.LOG_LEVEL))

    # Обработчик для файла
    file_handler = logging.FileHandler(settings.LOG_FILE, encoding='utf-8')
    file_handler.setLevel(getattr(logging, settings.LOG_LEVEL))

    # Форматтер
    formatter = logging.Formatter(settings.LOG_FORMAT)
    file_handler.setFormatter(formatter)

    # Добавляем обработчик
    logger.addHandler(file_handler)

    return logger


# Глобальный логгер
logger = setup_logger()