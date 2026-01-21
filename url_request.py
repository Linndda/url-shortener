"""Модуль для работы с HTTP запросами."""

import socket
from common import settings


def get_homepage_url(original_url):
    """
    Извлекает URL домашней страницы из полного URL.

    Args:
        original_url (str): Оригинальный URL

    Returns:
        str: URL домашней страницы
    """
    if not original_url:
        return ''

    url_lower = original_url.lower()

    # Находим позицию третьего слеша после протокола
    protocol_end = url_lower.find('://')
    if protocol_end == -1:
        return ''

    start_pos = protocol_end + 3
    first_slash = url_lower.find('/', start_pos)

    if first_slash == -1:
        return original_url

    return original_url[:first_slash]


def check_url_status(url):
    """
    Проверяет статус URL с помощью HTTP запроса.

    Args:
        url (str): URL для проверки

    Returns:
        int: Код статуса HTTP
    """
    from utils import regex

    if not regex.validate_url(url):
        return 0

    try:
        import urllib.request
        import urllib.error

        req = urllib.request.Request(
            url,
            headers={'User-Agent': settings.USER_AGENT}
        )

        with urllib.request.urlopen(req, timeout=settings.REQUEST_TIMEOUT) as response:
            return response.status
    except urllib.error.HTTPError as e:
        return e.code
    except (urllib.error.URLError, socket.timeout, ValueError):
        return 0
    except Exception:
        return 0