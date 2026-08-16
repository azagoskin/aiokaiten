# aiokaiten

Асинхронный Python-клиент для [Kaiten API](https://developers.kaiten.ru) на `httpx`, с выбором
бэкенда сериализации моделей — `pydantic` (по умолчанию) или `marshmallow`.

## Установка

```bash
pip install aiokaiten             # бэкенд pydantic (по умолчанию)
pip install aiokaiten[marshmallow]  # + бэкенд marshmallow
```

## Использование

```python
import asyncio
import os

from aiokaiten import AsyncKaiten


async def main() -> None:
    async with AsyncKaiten(domain="mycompany", token=os.environ["KAITEN_TOKEN"]) as kaiten:
        card = await kaiten.cards.get(123)
        print(card.title)

        async for card in kaiten.cards.iter_all(board_id=42):
            print(card.id, card.title)


asyncio.run(main())
```

`domain` — поддомен вашей компании в Kaiten (`https://<domain>.kaiten.ru`). `token` — bearer
API-токен из настроек профиля Kaiten.

Бэкенд сериализации моделей выбирается параметром `backend`:

```python
async with AsyncKaiten(domain="mycompany", token=token, backend="marshmallow") as kaiten:
    ...
```

Классы моделей (`Card`, `CardCreate` и т.д.) одни и те же независимо от бэкенда — меняется
только то, чем они валидируются/сериализуются под капотом. `backend="marshmallow"` требует
`pip install aiokaiten[marshmallow]`.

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

## Разработка

```bash
uv sync --all-extras
uv run pytest
uv run ruff check .
uv run mypy src
```
