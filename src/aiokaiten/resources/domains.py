"""Доменные пространства имён поверх плоских ``*Resource``-классов.

Каждый класс здесь наследует свой «главный» ресурс домена
(например, ``Cards`` наследует ``CardsResource`` — поэтому
``kaiten.cards.get(...)`` работает напрямую) и добавляет
саб-ресурсы как атрибуты (``kaiten.cards.comments``,
``kaiten.cards.blockers`` и т. д.), чтобы API было сгруппировано
по доменам, а не одним плоским списком на ``AsyncKaiten``.
"""

from __future__ import annotations

from .._serialization import Codec
from .._transport import Transport
from .automations import AutomationsResource
from .boards import BoardsResource
from .card_allowed_users import CardAllowedUsersResource
from .card_blocker_categories import CardBlockerCategoriesResource
from .card_blocker_users import CardBlockerUsersResource
from .card_blockers import CardBlockersResource
from .card_checklist_items import CardChecklistItemsResource
from .card_checklists import CardChecklistsResource
from .card_children import CardChildrenResource
from .card_comments import CardCommentsResource
from .card_external_links import CardExternalLinksResource
from .card_files import CardFilesResource
from .card_members import CardMembersResource
from .card_service_desk_recipients import CardServiceDeskRecipientsResource
from .card_sla import CardSlaResource
from .card_tags import CardTagsResource
from .card_time_logs import CardTimeLogsResource
from .card_type_tree_entities import CardTypeTreeEntitiesResource
from .card_types import CardTypesResource
from .cards import CardsResource
from .checklist_items import ChecklistItemsResource
from .checklists import ChecklistsResource
from .columns import ColumnsResource
from .company_users import CompanyUsersResource
from .custom_directories import CustomDirectoriesResource
from .custom_directory_fields import CustomDirectoryFieldsResource
from .custom_directory_records import CustomDirectoryRecordsResource
from .custom_properties import CustomPropertiesResource
from .custom_property_catalog_values import CustomPropertyCatalogValuesResource
from .custom_property_collective_score_values import (
    CustomPropertyCollectiveScoreValuesResource,
)
from .custom_property_collective_vote_values import (
    CustomPropertyCollectiveVoteValuesResource,
)
from .custom_property_select_values import CustomPropertySelectValuesResource
from .custom_property_tree_entities import CustomPropertyTreeEntitiesResource
from .document_groups import DocumentGroupsResource
from .document_schemas import DocumentSchemasResource
from .documents import DocumentsResource
from .group_admins import GroupAdminsResource
from .group_entities import GroupEntitiesResource
from .group_users import GroupUsersResource
from .groups import GroupsResource
from .iterations import IterationsResource
from .lanes import LanesResource
from .restricted_access_card_files import RestrictedAccessCardFilesResource
from .restricted_access_comment_files import (
    RestrictedAccessCommentFilesResource,
)
from .restricted_access_custom_property_files import (
    RestrictedAccessCustomPropertyFilesResource,
)
from .space_template_checklist_items import SpaceTemplateChecklistItemsResource
from .space_template_checklists import SpaceTemplateChecklistsResource
from .space_users import SpaceUsersResource
from .spaces import SpacesResource
from .subcolumns import SubcolumnsResource
from .user_roles import UserRolesResource
from .users import UsersResource


class CardBlockers(CardBlockersResource):
    def __init__(self, transport: Transport, codec: Codec) -> None:
        super().__init__(transport, codec)
        self.users = CardBlockerUsersResource(transport, codec)
        self.categories = CardBlockerCategoriesResource(transport, codec)


class CardChecklists(CardChecklistsResource):
    def __init__(self, transport: Transport, codec: Codec) -> None:
        super().__init__(transport, codec)
        self.items = CardChecklistItemsResource(transport, codec)


class CardComments(CardCommentsResource):
    def __init__(self, transport: Transport, codec: Codec) -> None:
        super().__init__(transport, codec)
        self.files = RestrictedAccessCommentFilesResource(transport, codec)


class CardTypes(CardTypesResource):
    def __init__(self, transport: Transport, codec: Codec) -> None:
        super().__init__(transport, codec)
        self.tree_entities = CardTypeTreeEntitiesResource(transport, codec)


class Cards(CardsResource):
    def __init__(self, transport: Transport, codec: Codec) -> None:
        super().__init__(transport, codec)
        self.allowed_users = CardAllowedUsersResource(transport, codec)
        self.blockers = CardBlockers(transport, codec)
        self.checklists = CardChecklists(transport, codec)
        self.children = CardChildrenResource(transport, codec)
        self.comments = CardComments(transport, codec)
        self.external_links = CardExternalLinksResource(transport, codec)
        self.files = CardFilesResource(transport, codec)
        self.restricted_files = RestrictedAccessCardFilesResource(
            transport, codec
        )
        self.members = CardMembersResource(transport, codec)
        self.service_desk_recipients = CardServiceDeskRecipientsResource(
            transport, codec
        )
        self.sla = CardSlaResource(transport, codec)
        self.tags = CardTagsResource(transport, codec)
        self.time_logs = CardTimeLogsResource(transport, codec)
        self.types = CardTypes(transport, codec)


class Columns(ColumnsResource):
    def __init__(self, transport: Transport, codec: Codec) -> None:
        super().__init__(transport, codec)
        self.subcolumns = SubcolumnsResource(transport, codec)


class Boards(BoardsResource):
    def __init__(self, transport: Transport, codec: Codec) -> None:
        super().__init__(transport, codec)
        self.columns = Columns(transport, codec)
        self.lanes = LanesResource(transport, codec)


class SpaceTemplateChecklists(SpaceTemplateChecklistsResource):
    def __init__(self, transport: Transport, codec: Codec) -> None:
        super().__init__(transport, codec)
        self.items = SpaceTemplateChecklistItemsResource(transport, codec)


class Spaces(SpacesResource):
    def __init__(self, transport: Transport, codec: Codec) -> None:
        super().__init__(transport, codec)
        self.users = SpaceUsersResource(transport, codec)
        self.automations = AutomationsResource(transport, codec)
        self.iterations = IterationsResource(transport, codec)
        self.template_checklists = SpaceTemplateChecklists(transport, codec)


class Users(UsersResource):
    def __init__(self, transport: Transport, codec: Codec) -> None:
        super().__init__(transport, codec)
        self.roles = UserRolesResource(transport, codec)
        self.company = CompanyUsersResource(transport, codec)


class Groups(GroupsResource):
    def __init__(self, transport: Transport, codec: Codec) -> None:
        super().__init__(transport, codec)
        self.admins = GroupAdminsResource(transport, codec)
        self.entities = GroupEntitiesResource(transport, codec)
        self.users = GroupUsersResource(transport, codec)


class CustomProperties(CustomPropertiesResource):
    def __init__(self, transport: Transport, codec: Codec) -> None:
        super().__init__(transport, codec)
        self.tree_entities = CustomPropertyTreeEntitiesResource(
            transport, codec
        )
        self.select_values = CustomPropertySelectValuesResource(
            transport, codec
        )
        self.catalog_values = CustomPropertyCatalogValuesResource(
            transport, codec
        )
        self.collective_score_values = (
            CustomPropertyCollectiveScoreValuesResource(transport, codec)
        )
        self.collective_vote_values = (
            CustomPropertyCollectiveVoteValuesResource(transport, codec)
        )
        self.restricted_files = RestrictedAccessCustomPropertyFilesResource(
            transport, codec
        )


class CustomDirectories(CustomDirectoriesResource):
    def __init__(self, transport: Transport, codec: Codec) -> None:
        super().__init__(transport, codec)
        self.fields = CustomDirectoryFieldsResource(transport, codec)
        self.records = CustomDirectoryRecordsResource(transport, codec)


class Documents(DocumentsResource):
    def __init__(self, transport: Transport, codec: Codec) -> None:
        super().__init__(transport, codec)
        self.groups = DocumentGroupsResource(transport, codec)
        self.schemas = DocumentSchemasResource(transport, codec)


class Checklists(ChecklistsResource):
    def __init__(self, transport: Transport, codec: Codec) -> None:
        super().__init__(transport, codec)
        self.items = ChecklistItemsResource(transport, codec)


__all__ = [
    "Boards",
    "CardBlockers",
    "CardChecklists",
    "CardComments",
    "CardTypes",
    "Cards",
    "Checklists",
    "Columns",
    "CustomDirectories",
    "CustomProperties",
    "Documents",
    "Groups",
    "SpaceTemplateChecklists",
    "Spaces",
    "Users",
]
