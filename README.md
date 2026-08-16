# aiokaiten

> [!IMPORTANT]
> Это **неофициальная** библиотека. Проект не аффилирован с Kaiten, не разработан и не
> поддерживается компанией-владельцем продукта. Используется публичный REST API Kaiten —
> актуальность и стабильность самого API вне зоны ответственности этого пакета.

Асинхронный Python-клиент для [Kaiten API](https://developers.kaiten.ru) на `httpx`, с выбором
бэкенда сериализации моделей — `pydantic` (по умолчанию) или `marshmallow`.

## Установка

```bash
pip install aiokaiten               # бэкенд pydantic (по умолчанию)
pip install aiokaiten[marshmallow]  # + бэкенд marshmallow
```

Либо добавьте зависимость в `pyproject.toml`:

```toml
dependencies = [
  "aiokaiten>=0.1.0,<1",
]
```

### Поддерживаемые версии Python

Python 3.10 и новее.

## Использование

```python
import asyncio
import os

from aiokaiten import AsyncKaiten


async def main() -> None:
    async with AsyncKaiten(domain="mycompany", token=os.environ["KAITEN_TOKEN"]) as kaiten:
        card = await kaiten.cards.get(123)
        print(f"Card: {card.title}")

        async for card in kaiten.cards.iter_all(board_id=42):
            print(f"card: {card.id} {card.title}")


asyncio.run(main())
```

`domain` — поддомен вашей компании в Kaiten (`https://<domain>.kaiten.ru`). `token` — bearer
API-токен из настроек профиля Kaiten (`/profile/api-key`).

Клиент всегда асинхронный — явно закрывайте его через `async with` (рекомендуется) либо вызывая
`await kaiten.close()`.

### Выбор бэкенда сериализации

По умолчанию модели валидируются и сериализуются через `pydantic`. Если в проекте уже
используется `marshmallow` и не хочется тянуть вторую библиотеку валидации — переключитесь
параметром `backend`:

```python
from aiokaiten import AsyncKaiten

async with AsyncKaiten(domain="mycompany", token=token, backend="marshmallow") as kaiten:
    ...
```

Классы моделей (`Card`, `CardCreate` и т. д.) одни и те же независимо от бэкенда — меняется
только то, чем они валидируются под капотом. `backend="marshmallow"` требует
`pip install aiokaiten[marshmallow]`; без установленного пакета `AsyncKaiten(..., backend="marshmallow")`
кинет `ImportError` с понятной подсказкой, а не упадёт с невнятной трассировкой.

Более полный пример, охватывающий практически весь функционал клиента (пространства, доски,
карточки со всеми саб-ресурсами, пользовательские свойства и справочники, документы, группы,
пагинацию и обработку ошибок), — в [`examples/basic.py`](examples/basic.py).

## Документация

Эта библиотека — тонкая типизированная обёртка над REST API Kaiten, отдельной SDK-документации
у неё нет. Основной источник по семантике полей и эндпоинтов — официальная
[документация Kaiten API](https://developers.kaiten.ru).

## Возможности

- Полностью асинхронный клиент (`httpx.AsyncClient` под капотом); можно передать свой клиент
  через `httpx_client=` — для переиспользования пула соединений или для тестов
  (`httpx.MockTransport`/`respx`).
- Типизированные модели запросов/ответов с выбором бэкенда сериализации: `pydantic` (по
  умолчанию) или `marshmallow` (`pip install aiokaiten[marshmallow]`), см. `backend=` у
  `AsyncKaiten`.
- Автоматическая пагинация: `.list()` — одна страница, `.iter_all()` — асинхронный генератор
  по всем страницам (для эндпоинтов, поддерживающих `limit`/`offset`).
- Локальное ограничение частоты запросов (по умолчанию 50 req/s) плюс ретраи на `5xx` с backoff
  (с учётом `Retry-After`/`X-RateLimit-Reset`, если присутствуют в ответе). Лимит Kaiten общий
  для всех клиентов компании одновременно, а не персональный — поэтому на `429` клиент не
  ждёт полное заявленное окно, а быстро повторяет запрос с минимальной паузой (0.1 с, до
  `max_rate_limit_retries` раз).
- Типизированная иерархия исключений (`KaitenAuthError`, `KaitenNotFoundError`,
  `KaitenValidationError`, `KaitenRateLimitError`, `KaitenServerError`), можно ловить как
  точечно, так и в общем виде через `KaitenAPIError`.
- Загрузка файлов (`multipart/form-data`) и скачивание по подписанной ссылке (redirect-эндпоинты
  restricted-access-файлов).

### Обработка ошибок

```python
from aiokaiten import AsyncKaiten, KaitenAPIError, KaitenNotFoundError

async with AsyncKaiten(domain="mycompany", token=token) as kaiten:
    try:
        await kaiten.cards.get(123)
    except KaitenNotFoundError:
        print("карточка не найдена")
    except KaitenAPIError as exc:
        print(f"ошибка API: {exc.status_code} {exc.payload}")
```

## Покрытие API

Реализован весь REST API из [спецификации Kaiten](https://developers.kaiten.ru) одним плоским
списком ресурсов на `AsyncKaiten` (без вложенности, например `kaiten.card_comments.add(...)`):

`spaces`, `boards`, `columns`, `subcolumns`, `lanes`, `sprints`, `users`, `user_roles`,
`space_users`, `company_users`, `cards`, `card_blockers`, `card_blocker_categories`,
`card_blocker_users`, `card_tags`, `card_sla`, `card_comments`, `card_external_links`,
`card_children`, `card_members`, `card_service_desk_recipients`, `card_time_logs`,
`card_checklists`, `card_checklist_items`, `card_files`, `restricted_access_card_files`,
`restricted_access_comment_files`, `restricted_access_custom_property_files`,
`card_allowed_users`, `tags`, `card_types`, `card_type_tree_entities`, `timesheet`,
`custom_properties`, `custom_property_tree_entities`, `custom_property_select_values`,
`custom_property_catalog_values`, `custom_property_collective_score_values`,
`custom_property_collective_vote_values`, `custom_directories`, `custom_directory_fields`,
`custom_directory_records`, `service_desk_services`, `checklists`, `checklist_items`,
`automations`, `groups`, `group_users`, `group_admins`, `group_entities`, `tree_entity_roles`,
`tree_entities`, `space_template_checklists`, `space_template_checklist_items`, `documents`,
`document_schemas`, `document_groups`, `audit_logs`, `iterations`.

Webhooks, SCIM, Imports, User Metadata и Addons — отдельные протоколы/продукты Kaiten вне
REST API и в этот клиент не входят.

## Известные расхождения со спецификацией Kaiten API

Официальная документация ([developers.kaiten.ru](https://developers.kaiten.ru)) в ряде мест не
совпадает с тем, что реально отдаёт рабочий сервер. Ниже — то, что удалось подтвердить не
гипотетически, а по настоящим curl-ответам рабочего инстанса.
Модели библиотеки приведены в соответствие с тем, что реально
приходит по сети, а не с тем, что написано в документации, — расхождения фиксируем здесь, чтобы
при обновлении спецификации или при переносе клиента на другой рабочий сервер было с чем
сверяться.

### Тип поля в документации не совпадает с реальным

| Поле | По документации | Реально с сервера |
| --- | --- | --- |
| `User.apps_permissions`, `SpaceUser.apps_permissions`, `SpaceUserMembership.apps_permissions` | `string` | целое число |
| `CardChecklist.fts_version` | `string` | целое число |
| `CardType.card_properties` | `array` (не помечено как nullable) | иногда `null` |
| `Document.data`, `DocumentGroup`-аналог | `object` (ProseMirror JSON) | строка — сериализованный JSON, не распарсенный объект |
| `Document.id`, `DocumentGroup.id` | `integer` в операциях Get/Update/Remove, но `string` в операции Create (спецификация противоречит сама себе) | всегда строка — тот же UUID, что и в `uid` |

### Поле не документировано вовсе

`Card.tag_ids` реально присутствует в ответе (и может быть `null`), но ни в одной операции
спецификации не описано в теле ответа.

### Форма ответа не совпадает

`GET /users/current/blockers` документирован как объект-обёртка
(`{"blocked_cards": [...], "summary": {...}}`, `valueType: "Objects"`), а рабочий сервер реально
отдаёт голый список. Проверено только на пустом ответе (`[]`) — реальных данных с
непустым списком не нашлось, поэтому форма элементов списка остаётся недокументированной;
`card_blocker_users.list_for_current_user()` возвращает список как есть, без модели.

### Статус-коды валидации

Спецификация документирует `422` как код ошибки валидации для части операций, но во всех
собранных примерах (около 300 реальных вызовов, включая намеренные «не хватает обязательного
поля») рабочий сервер ни разу не вернул `422` — только `400`. `KaitenValidationError` (422) в
`exceptions.py` остаётся в иерархии на случай, если спецификация всё же права для каких-то
непроверенных операций, но на практике ошибки валидации стоит ловить и через `400` (общий
`KaitenAPIError`), а не полагаться на `KaitenValidationError`.

### Эндпоинты без соответствия в спецификации

`restricted_access_card_files` и `restricted_access_custom_property_files`
(`GET`/`PATCH`/`DELETE .../files/{id}`, включая `.../content` для скачивания) реализованы по
аналогии с задокументированной группой `Restricted access comment files`, но группы с таким же
API для файлов карточек/пользовательских свойств в спецификации нет вообще — есть только
отдельная `Card files` (`PUT`/`PATCH`/`DELETE`, без `GET` и без `/content`). Не подтверждено ни
задокументированно, ни живым вызовом — при использовании этих двух классов стоит перепроверить
поведение на своём сервере.

## Разработка

Для установки зависимостей (включая `marshmallow` для локального прогона всех тестов):

```sh
uv sync --all-extras
```

Запуск тестов, линтера и проверки типов:

```sh
uv run pytest
uv run ruff check .
uv run mypy src
```

Попробовать библиотеку в REPL:

```sh
uv run python
```

```python
>>> import asyncio, os
>>> from aiokaiten import AsyncKaiten
>>> async def main():
...     async with AsyncKaiten(domain=os.environ["KAITEN_DOMAIN"], token=os.environ["KAITEN_TOKEN"]) as kaiten:
...         return await kaiten.users.me()
>>> asyncio.run(main())
```

## Обратная связь

Баги, вопросы и предложения — через *Issues* в этом репозитории. Учитывайте, что это
неофициальный клиент: сообщать о проблемах в самом API Kaiten (не в этой библиотеке) нужно в
поддержку Kaiten напрямую.

### Вклад в проект

*Pull request*'ы приветствуются.

## Лицензия

[GNU General Public License v3.0](LICENSE)
