"""Модуль с функциями для работы с регулярными выражениями."""

from common import regex_rules


def validate_url(url):
    """
    Проверяет корректность URL.

    Args:
        url (str): URL для проверки

    Returns:
        bool: True если URL корректен, иначе False
    """
    if not url:
        return False

    url_lower = url.lower()
    return bool(regex_rules.URL_PATTERN.match(url_lower))


def extract_domain(url):
    """
    Извлекает доменное имя из URL.

    Args:
        url (str): URL

    Returns:
        str: Доменное имя или пустая строка
    """
    if not url:
        return ''

    url_lower = url.lower()
    match = regex_rules.DOMAIN_PATTERN.match(url_lower)

    if match:
        return match.group(3)
    return ''


def validate_short_url(short_url):
    """
    Проверяет корректность короткого URL.

    Args:
        short_url (str): Короткий URL

    Returns:
        bool: True если короткий URL корректен, иначе False
    """
    if not short_url:
        return False

    short_url_lower = short_url.lower()
    return bool(regex_rules.SHORT_URL_PATTERN.match(short_url_lower))


def validate_alias(alias):
    """
    Проверяет корректность псевдонима.

    Args:
        alias (str): Псевдоним

    Returns:
        bool: True если псевдоним корректен, иначе False
    """
    if not alias:
        return False

    alias_lower = alias.lower()
    return bool(regex_rules.ALIAS_PATTERN.match(alias_lower))


def extract_short_code(short_url):
    """
    Извлекает короткий код из короткого URL.

    Args:
        short_url (str): Короткий URL

    Returns:
        str: Короткий код
    """
    if not short_url:
        return ''

    short_url_lower = short_url.lower()
    parts = short_url_lower.split('/')

    if len(parts) >= 2:
        return parts[-1]
    return ''