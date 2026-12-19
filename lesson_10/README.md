# Автотесты Swag Labs (Page Object + Playwright + Allure)

Проект содержит автотесты интернет-магазина Swag Labs, построенные по паттерну
**Page Object** на Python с использованием `pytest`, `playwright` и `allure-pytest`.

## Структура проекта

- `login_page.py` — страница авторизации (`LoginPage`).
- `inventory_page.py` — страница каталога товаров (`InventoryPage`).
- `cart_page.py` — страница корзины (`CartPage`).
- `test_shop.py` — автотесты с разметкой шагов и проверок Allure.

## Установка зависимостей

```powershell
python -m pip install pytest pytest-playwright allure-pytest
python -m playwright install
```

## Запуск тестов для формирования отчёта

Перейдите в папку `lesson_10` и выполните запуск тестов с сохранением результатов
в папку `allure-results`:

```powershell
python -m pytest --alluredir=allure-results --clean-alluredir
```

Флаг `--clean-alluredir` очищает предыдущие результаты перед новым прогоном.

## Просмотр сформированного отчёта

### Вариант 1: временный запуск в браузере

```powershell
allure serve allure-results
```

Чтобы остановить локальный сервер в терминале Windows, нажмите `Ctrl + C`,
затем введите `Y` и нажмите `Enter`.

### Вариант 2: генерация статического отчёта в папку

```powershell
allure generate allure-results -o allure-report --clean
allure open allure-report
```

Папки `allure-results` и `allure-report` добавлены в `.gitignore` и не
отправляются в репозиторий.
