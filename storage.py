"""Модуль для работы с хранилищем данных."""

import json
import os
from common import settings


def load_data(file_path):
    """
    Загружает данные из JSON файла.

    Args:
        file_path (str): Путь к файлу

    Returns:
        dict: Загруженные данные или пустой словарь
    """
    if not os.path.exists(file_path):
        return {}

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        return {}


def save_data(file_path, data):
    """
    Сохраняет данные в JSON файл.

    Args:
        file_path (str): Путь к файлу
        data (dict): Данные для сохранения
    """
    try:
        with open(file_path, 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
        return True
    except IOError:
        return False


def load_aliases():
    """
    Загружает данные о псевдонимах.

    Returns:
        dict: Данные о псевдонимах
    """
    return load_data(settings.ALIASES_FILE)


def save_aliases(aliases):
    """
    Сохраняет данные о псевдонимах.

    Args:
        aliases (dict): Данные о псевдонимах
    """
    return save_data(settings.ALIASES_FILE, aliases)


def load_urls():
    """
    Загружает данные о URL.

    Returns:
        dict: Данные о URL
    """
    return load_data(settings.URLS_FILE)


def save_urls(urls):
    """
    Сохраняет данные о URL.

    Args:
        urls (dict): Данные о URL
    """
    return save_data(settings.URLS_FILE, urls)


def add_alias(alias, homepage):
    """
    Добавляет новый псевдоним.

    Args:
        alias (str): Псевдоним
        homepage (str): Домашняя страница

    Returns:
        bool: True если успешно добавлено, иначе False
    """
    aliases = load_aliases()

    if alias in aliases:
        return False

    aliases[alias] = homepage
    return save_aliases(aliases)


def get_homepage_by_alias(alias):
    """
    Получает домашнюю страницу по псевдониму.

    Args:
        alias (str): Псевдоним

    Returns:
        str: Домашняя страница или None
    """
    aliases = load_aliases()
    return aliases.get(alias)


def add_url(short_url, original_url):
    """
    Добавляет новую сокращенную ссылку.

    Args:
        short_url (str): Короткий URL
        original_url (str): Оригинальный URL

    Returns:
        bool: True если успешно добавлено, иначе False
    """
    urls = load_urls()

    if short_url in urls:
        return False

    urls[short_url] = original_url
    return save_urls(urls)


def get_original_by_short(short_url):
    """
    Получает оригинальный URL по короткому.

    Args:
        short_url (str): Короткий URL

    Returns:
        str: Оригинальный URL или None
    """
    urls = load_urls()
    return urls.get(short_url)


def get_all_data():
    """
    Получает все сохраненные данные.

    Returns:
        tuple: (aliases, urls)
    """
    return load_aliases(), load_urls()


def initialize_storage():
    """
    Инициализирует хранилище данных.
    """
    if not os.path.exists(settings.STORAGE_DIR):
        os.makedirs(settings.STORAGE_DIR)

    # Создаем пустые файлы если они не существуют
    if not os.path.exists(settings.ALIASES_FILE):
        save_aliases({})

    if not os.path.exists(settings.URLS_FILE):
        save_urls({})