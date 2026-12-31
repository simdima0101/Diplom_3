# Diplom_3

UI-автотесты для веб-приложения Stellar Burgers в Google Chrome и Mozilla Firefox.

Библиотеки: `pytest`, `selenium`, `requests`, `allure-pytest`.

## Что проверяется

- `tests/test_main_functionality.py` — переходы, окно ингредиента, счётчик ингредиента
- `tests/test_order_feed.py` — счётчики и номер заказа в разделе «Лента заказов»

## Структура

- `locators/` — локаторы элементов
- `pages/` — страницы (Page Object)
- `data.py` — адреса страниц и API
- `helpers.py` — генерация данных пользователя
- `conftest.py` — запуск браузеров, создание и удаление пользователя

## Запуск

Нужны установленные Google Chrome и Mozilla Firefox.

Установить зависимости:

    pip install -r requirements.txt

Запустить тесты в двух браузерах и собрать данные для отчёта:

    pytest tests --alluredir=allure_results

Только в одном браузере:

    pytest tests -k chrome

Открыть отчёт Allure:

    allure serve allure_results
