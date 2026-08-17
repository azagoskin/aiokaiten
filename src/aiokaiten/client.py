from __future__ import annotations

from types import TracebackType

import httpx

from ._serialization import Backend, get_codec
from ._transport import Transport
from .resources import (
    AuditLogsResource,
    Boards,
    Cards,
    Checklists,
    CustomDirectories,
    CustomProperties,
    Documents,
    Groups,
    ServiceDeskServicesResource,
    Spaces,
    SprintsResource,
    TagsResource,
    TimesheetResource,
    TreeEntitiesResource,
    TreeEntityRolesResource,
    Users,
)

DEFAULT_API_VERSION = "v1"


class AsyncKaiten:
    """Точка входа в библиотеку.

    Пример:
        async with AsyncKaiten(
            domain="mycompany", token=os.environ["KAITEN_TOKEN"]
        ) as kaiten:
            card = await kaiten.cards.get(123)
            async for card in kaiten.cards.iter_all(board_id=42):
                ...

    ``httpx_client`` позволяет передать свой ``httpx.AsyncClient``
    (например, настроенный на ``httpx.MockTransport``/``respx`` в
    тестах, или общий клиент со своими настройками пула
    соединений/прокси). Если он передан, у него уже должен быть
    выставлен ``base_url`` на ваш инстанс Kaiten.

    Ресурсы API сгруппированы по доменам на атрибутах экземпляра,
    например ``kaiten.cards.comments.add(...)``,
    ``kaiten.cards.blockers.list(...)``,
    ``kaiten.custom_properties.select_values.list(...)``.

    Лимит запросов в секунду у Kaiten общий для всех клиентов
    компании одновременно, а не персональный для каждого — поэтому
    локальный лимитер (``requests_per_second``) не гарантирует
    отсутствие 429. При 429 клиент быстро повторяет запрос с
    минимальной паузой (не полагаясь на
    ``Retry-After``/``X-RateLimit-Reset``, которые отражают чужую
    нагрузку и часто завышены) до ``max_rate_limit_retries`` раз.

    ``backend`` выбирает бэкенд сериализации моделей: ``"pydantic"``
    (по умолчанию, входит в базовые зависимости) или
    ``"marshmallow"`` (требует
    ``pip install aiokaiten[marshmallow]``). Публичные классы
    моделей (``Card``, ``CardCreate`` и т.д.) одни и те же
    независимо от бэкенда.
    """

    def __init__(
        self,
        domain: str,
        token: str,
        *,
        api_version: str = DEFAULT_API_VERSION,
        backend: Backend = "pydantic",
        httpx_client: httpx.AsyncClient | None = None,
        timeout: float = 30.0,
        max_retries: int = 3,
        max_rate_limit_retries: int = 20,
        requests_per_second: float = 50.0,
        client_name: str | None = None,
        client_version: str | None = None,
    ) -> None:
        base_url = f"https://{domain}.kaiten.ru/api/{api_version}"
        self._transport = Transport(
            base_url=base_url,
            token=token,
            client=httpx_client,
            timeout=timeout,
            max_retries=max_retries,
            max_rate_limit_retries=max_rate_limit_retries,
            requests_per_second=requests_per_second,
            client_name=client_name,
            client_version=client_version,
        )
        codec = get_codec(backend)

        self.audit_logs = AuditLogsResource(self._transport, codec)
        self.boards = Boards(self._transport, codec)
        self.cards = Cards(self._transport, codec)
        self.checklists = Checklists(self._transport, codec)
        self.custom_directories = CustomDirectories(self._transport, codec)
        self.custom_properties = CustomProperties(self._transport, codec)
        self.documents = Documents(self._transport, codec)
        self.groups = Groups(self._transport, codec)
        self.service_desk_services = ServiceDeskServicesResource(
            self._transport, codec
        )
        self.spaces = Spaces(self._transport, codec)
        self.sprints = SprintsResource(self._transport, codec)
        self.tags = TagsResource(self._transport, codec)
        self.timesheet = TimesheetResource(self._transport, codec)
        self.tree_entities = TreeEntitiesResource(self._transport, codec)
        self.tree_entity_roles = TreeEntityRolesResource(self._transport, codec)
        self.users = Users(self._transport, codec)

    async def __aenter__(self) -> AsyncKaiten:
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        await self.close()

    async def close(self) -> None:
        await self._transport.aclose()
