"""Главный модуль сервиса сокращения ссылок."""

import random
from common import messages, settings
from logger.utils import url_request, storage, regex
from logger import config

# Инициализация логгера
logger = config.logger


def generate_short_code(length):
    """
    Генерирует случайный короткий код.

    Args:
        length (int): Длина кода

    Returns:
        str: Сгенерированный код
    """
    chars = settings.SHORT_CODE_CHARS
    return ''.join(random.choice(chars) for _ in range(length))


def get_short_domain(domain):
    """
    Получает короткий домен для основного домена.

    Args:
        domain (str): Основной домен

    Returns:
        str: Короткий домен
    """
    return settings.SHORT_DOMAINS.get(domain, settings.SHORT_DOMAINS['default'])


def register_short_url():
    """
    Регистрирует короткий URL по стандартному URL.
    """
    print(messages.INPUT_ORIGINAL_URL)
    original_url = input().strip()

    # Проверяем валидность URL
    if not regex.validate_url(original_url):
        print(messages.ERROR_INVALID_URL)
        logger.warning(f"Некорректный URL: {original_url}")
        return

    # Извлекаем домен
    domain = regex.extract_domain(original_url)
    if not domain:
        print(messages.ERROR_INVALID_DOMAIN)
        logger.warning(f"Не удалось извлечь домен из URL: {original_url}")
        return

    # Проверяем, не сокращен ли уже этот URL
    urls = storage.load_urls()
    for short_url, stored_url in urls.items():
        if stored_url == original_url:
            print(f"Этот URL уже сокращен: {short_url}")
            return

    # Генерируем короткий код
    short_code = generate_short_code(settings.SHORT_URL_LENGTH)
    short_domain = get_short_domain(domain)
    short_url = f"{short_domain}/{short_code}"

    # Получаем домашнюю страницу
    homepage = url_request.get_homepage_url(original_url)
    alias = domain

    # Сохраняем псевдоним
    if not storage.get_homepage_by_alias(alias):
        storage.add_alias(alias, homepage)

    # Сохраняем сокращенную ссылку
    if storage.add_url(short_url, original_url):
        print(messages.SUCCESS_REGISTRATION)
        print(f"Короткий интернет-адрес: {short_url}")
        print(f"Псевдоним домашней страницы: {alias}")
        print(f"Стандартный интернет-адрес: {original_url}")
        logger.info(f"Зарегистрирован новый URL: {original_url} -> {short_url}")
    else:
        print(messages.ERROR_URL_EXISTS)
        logger.error(f"Ошибка при регистрации URL: {original_url}")


def get_homepage_by_alias():
    """
    Получает домашнюю страницу по псевдониму.
    """
    print(messages.INPUT_ALIAS)
    alias_input = input().strip().lower()

    homepage = storage.get_homepage_by_alias(alias_input)

    if not homepage:
        print(messages.ERROR_ALIAS_NOT_FOUND)
        logger.warning(f"Псевдоним не найден: {alias_input}")
        return

    # Проверяем статус страницы
    status_code = url_request.check_url_status(homepage)

    print(messages.SUCCESS_HOMEPAGE_FOUND)
    print(messages.FORMAT_HOMEPAGE.format(
        homepage=homepage,
        alias=alias_input,
        status_code=status_code
    ))
    logger.info(f"Найдена домашняя страница: {alias_input} -> {homepage}")


def get_original_by_short():
    """
    Получает стандартный интернет-адрес по короткому URL.
    """
    print(messages.INPUT_SHORT_URL)
    short_url_input = input().strip().lower()

    # Проверяем валидность короткого URL
    if not regex.validate_short_url(short_url_input):
        print(messages.ERROR_INVALID_URL)
        logger.warning(f"Некорректный короткий URL: {short_url_input}")
        return

    original_url = storage.get_original_by_short(short_url_input)

    if not original_url:
        print(messages.ERROR_SHORT_URL_NOT_FOUND)
        logger.warning(f"Короткий URL не найден: {short_url_input}")
        return

    # Проверяем статус страницы
    status_code = url_request.check_url_status(original_url)

    print(messages.SUCCESS_ORIGINAL_FOUND)
    print(messages.FORMAT_ORIGINAL_URL.format(
        original_url=original_url,
        short_url=short_url_input,
        status_code=status_code
    ))
    logger.info(f"Найден оригинальный URL: {short_url_input} -> {original_url}")


def show_all_data():
    """
    Показывает все сохраненные данные.
    """
    aliases, urls = storage.get_all_data()

    if not aliases and not urls:
        print(messages.FORMAT_EMPTY_DATA)
        return

    # Форматируем псевдонимы
    aliases_text = []
    for alias, homepage in sorted(aliases.items()):
        aliases_text.append(messages.FORMAT_ALIAS_ITEM.format(
            alias=alias, homepage=homepage
        ))

    # Форматируем URL
    urls_text = []
    for short_url, original_url in sorted(urls.items()):
        urls_text.append(messages.FORMAT_URL_ITEM.format(
            short_url=short_url, original_url=original_url
        ))

    print(messages.FORMAT_ALL_DATA.format(
        aliases="\n".join(aliases_text) if aliases_text else messages.FORMAT_EMPTY_DATA,
        urls="\n".join(urls_text) if urls_text else messages.FORMAT_EMPTY_DATA
    ))
    logger.info("Выведены все сохраненные данные")


def main():
    """
    Главная функция приложения.
    """
    # Инициализация хранилища
    storage.initialize_storage()

    logger.info("Сервис сокращения ссылок запущен")

    while True:
        print(messages.MENU_TITLE)
        print(messages.MENU_OPTIONS)

        choice_input = input(messages.INPUT_CHOICE).strip()

        # Проверяем корректность выбора
        if not choice_input.isdigit():
            print(messages.INVALID_CHOICE)
            continue

        choice = int(choice_input)

        if choice == 1:
            register_short_url()
        elif choice == 2:
            get_homepage_by_alias()
        elif choice == 3:
            get_original_by_short()
        elif choice == 4:
            show_all_data()
        elif choice == 5:
            print(messages.GOODBYE)
            logger.info("Сервис сокращения ссылок завершил работу")
            break
        else:
            print(messages.INVALID_CHOICE)

        # Пауза для удобства чтения
        input("\nНажмите Enter для продолжения...")


if __name__ == "__main__":
    main()