## Дипломный проект. Задание 3: UI-тесты
<hr>

## Студент: Симоненкова Людмила

## <h>Когорта: #27</h>
<hr>

## <h>Project: Stellar Burgers</h>

## <h>Инструкция по запуску:</h>

### <h>1. Установите зависимости:</h>

> pip install -r requirements.txt</h>

### <h>2. Запустить все тесты:</h>

> pytest tests

### <h>3. Посмотреть отчет по прогону html</h>

> allure serve allure_results


<hr>

<h3 align="left" style="color:green">Project files and description:</h3>

| Название файла              | Содержание файла                              |
|-----------------------------|------------------------------------------     |
| Tests dir                   | Директория с тестами                          |
| test_basic_functionality.py | Тесты на проверку основного функционала       |
| test_order_feed.py          | Тесты на проверку раздела "Лента заказов"     |
| conftest.py                 | Фикстуры                                      |
| data.py                     | Файл с константами                            |
| Locators dir                | Директория с локаторами                       |
| auth_page_locators.py       | Локаторы для страницы входа                   |
| main_page_locators.py       | Локаторы для главной страницы                 |
| order_feed_page_locators.py | Локаторы для страницы "Лента заказов"         |
| Pages dir                   | Директория с классами страниц                 |
| auth_page.py                | Методы для страницы авторизации               |
| base_page.py                | Базовые методы для работы со страницами       |
| main_page.py                | Методы для работы с гллавной страницей        |
| order_feed_page.py          | Методы для работы со страницей "Лента заказов"|
| requirements.txt            | Файл с зависимостями                          |
| allure-results.dir          | Папка с отчетами Allure                       |

