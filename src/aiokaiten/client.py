from __future__ import annotations

from types import TracebackType

import httpx

from ._serialization import Backend, get_codec
from ._transport import Transport
from .resources import (
    AuditLogsResource,
    AutomationsResource,
    BoardsResource,
    CardAllowedUsersResource,
    CardBlockerCategoriesResource,
    CardBlockersResource,
    CardBlockerUsersResource,
    CardChecklistItemsResource,
    CardChecklistsResource,
    CardChildrenResource,
    CardCommentsResource,
    CardExternalLinksResource,
    CardFilesResource,
    CardMembersResource,
    CardServiceDeskRecipientsResource,
    CardSlaResource,
    CardsResource,
    CardTagsResource,
    CardTimeLogsResource,
    CardTypesResource,
    CardTypeTreeEntitiesResource,
    ChecklistItemsResource,
    ChecklistsResource,
    ColumnsResource,
    CompanyUsersResource,
    CustomDirectoriesResource,
    CustomDirectoryFieldsResource,
    CustomDirectoryRecordsResource,
    CustomPropertiesResource,
    CustomPropertyCatalogValuesResource,
    CustomPropertyCollectiveScoreValuesResource,
    CustomPropertyCollectiveVoteValuesResource,
    CustomPropertySelectValuesResource,
    CustomPropertyTreeEntitiesResource,
    DocumentGroupsResource,
    DocumentSchemasResource,
    DocumentsResource,
    GroupAdminsResource,
    GroupEntitiesResource,
    GroupsResource,
    GroupUsersResource,
    IterationsResource,
    LanesResource,
    RestrictedAccessCardFilesResource,
    RestrictedAccessCommentFilesResource,
    RestrictedAccessCustomPropertyFilesResource,
    ServiceDeskServicesResource,
    SpacesResource,
    SpaceTemplateChecklistItemsResource,
    SpaceTemplateChecklistsResource,
    SpaceUsersResource,
    SprintsResource,
    SubcolumnsResource,
    TagsResource,
    TimesheetResource,
    TreeEntitiesResource,
    TreeEntityRolesResource,
    UserRolesResource,
    UsersResource,
)

DEFAULT_API_VERSION = "v1"


class AsyncKaiten:
    """Точка входа в библиотеку.

    Пример:
        async with AsyncKaiten(domain="mycompany", token=os.environ["KAITEN_TOKEN"]) as kaiten:
            card = await kaiten.cards.get(123)
            async for card in kaiten.cards.iter_all(board_id=42):
                ...

    ``httpx_client`` позволяет передать свой ``httpx.AsyncClient`` (например, настроенный на
    ``httpx.MockTransport``/``respx`` в тестах, или общий клиент со своими настройками пула
    соединений/прокси). Если он передан, у него уже должен быть выставлен ``base_url`` на
    ваш инстанс Kaiten.

    Все ресурсы API доступны как атрибуты экземпляра одним плоским списком (без вложенности),
    например ``kaiten.card_comments.add(...)``, ``kaiten.custom_property_select_values.list(...)``.

    Лимит запросов в секунду у Kaiten общий для всех клиентов компании одновременно, а не
    персональный для каждого — поэтому локальный лимитер (``requests_per_second``) не
    гарантирует отсутствие 429. При 429 клиент быстро повторяет запрос с минимальной паузой
    (не полагаясь на ``Retry-After``/``X-RateLimit-Reset``, которые отражают чужую нагрузку и
    часто завышены) до ``max_rate_limit_retries`` раз.

    ``backend`` выбирает бэкенд сериализации моделей: ``"pydantic"`` (по умолчанию, входит в
    базовые зависимости) или ``"marshmallow"`` (требует ``pip install aiokaiten[marshmallow]``).
    Публичные классы моделей (``Card``, ``CardCreate`` и т.д.) одни и те же независимо от
    бэкенда.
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
        self.automations = AutomationsResource(self._transport, codec)
        self.boards = BoardsResource(self._transport, codec)
        self.card_allowed_users = CardAllowedUsersResource(self._transport, codec)
        self.card_blocker_categories = CardBlockerCategoriesResource(self._transport, codec)
        self.card_blocker_users = CardBlockerUsersResource(self._transport, codec)
        self.card_blockers = CardBlockersResource(self._transport, codec)
        self.card_checklist_items = CardChecklistItemsResource(self._transport, codec)
        self.card_checklists = CardChecklistsResource(self._transport, codec)
        self.card_children = CardChildrenResource(self._transport, codec)
        self.card_comments = CardCommentsResource(self._transport, codec)
        self.card_external_links = CardExternalLinksResource(self._transport, codec)
        self.card_files = CardFilesResource(self._transport, codec)
        self.card_members = CardMembersResource(self._transport, codec)
        self.card_service_desk_recipients = CardServiceDeskRecipientsResource(
            self._transport, codec
        )
        self.card_sla = CardSlaResource(self._transport, codec)
        self.card_tags = CardTagsResource(self._transport, codec)
        self.card_time_logs = CardTimeLogsResource(self._transport, codec)
        self.card_type_tree_entities = CardTypeTreeEntitiesResource(self._transport, codec)
        self.card_types = CardTypesResource(self._transport, codec)
        self.cards = CardsResource(self._transport, codec)
        self.checklist_items = ChecklistItemsResource(self._transport, codec)
        self.checklists = ChecklistsResource(self._transport, codec)
        self.columns = ColumnsResource(self._transport, codec)
        self.company_users = CompanyUsersResource(self._transport, codec)
        self.custom_directories = CustomDirectoriesResource(self._transport, codec)
        self.custom_directory_fields = CustomDirectoryFieldsResource(self._transport, codec)
        self.custom_directory_records = CustomDirectoryRecordsResource(self._transport, codec)
        self.custom_properties = CustomPropertiesResource(self._transport, codec)
        self.custom_property_catalog_values = CustomPropertyCatalogValuesResource(
            self._transport, codec
        )
        self.custom_property_collective_score_values = CustomPropertyCollectiveScoreValuesResource(
            self._transport, codec
        )
        self.custom_property_collective_vote_values = CustomPropertyCollectiveVoteValuesResource(
            self._transport, codec
        )
        self.custom_property_select_values = CustomPropertySelectValuesResource(
            self._transport, codec
        )
        self.custom_property_tree_entities = CustomPropertyTreeEntitiesResource(
            self._transport, codec
        )
        self.document_groups = DocumentGroupsResource(self._transport, codec)
        self.document_schemas = DocumentSchemasResource(self._transport, codec)
        self.documents = DocumentsResource(self._transport, codec)
        self.group_admins = GroupAdminsResource(self._transport, codec)
        self.group_entities = GroupEntitiesResource(self._transport, codec)
        self.group_users = GroupUsersResource(self._transport, codec)
        self.groups = GroupsResource(self._transport, codec)
        self.iterations = IterationsResource(self._transport, codec)
        self.lanes = LanesResource(self._transport, codec)
        self.restricted_access_card_files = RestrictedAccessCardFilesResource(
            self._transport, codec
        )
        self.restricted_access_comment_files = RestrictedAccessCommentFilesResource(
            self._transport, codec
        )
        self.restricted_access_custom_property_files = RestrictedAccessCustomPropertyFilesResource(
            self._transport, codec
        )
        self.service_desk_services = ServiceDeskServicesResource(self._transport, codec)
        self.space_template_checklist_items = SpaceTemplateChecklistItemsResource(
            self._transport, codec
        )
        self.space_template_checklists = SpaceTemplateChecklistsResource(self._transport, codec)
        self.space_users = SpaceUsersResource(self._transport, codec)
        self.spaces = SpacesResource(self._transport, codec)
        self.sprints = SprintsResource(self._transport, codec)
        self.subcolumns = SubcolumnsResource(self._transport, codec)
        self.tags = TagsResource(self._transport, codec)
        self.timesheet = TimesheetResource(self._transport, codec)
        self.tree_entities = TreeEntitiesResource(self._transport, codec)
        self.tree_entity_roles = TreeEntityRolesResource(self._transport, codec)
        self.user_roles = UserRolesResource(self._transport, codec)
        self.users = UsersResource(self._transport, codec)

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
