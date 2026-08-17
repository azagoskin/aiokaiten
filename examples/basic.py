"""Развёрнутый пример использования aiokaiten — демонстрирует
практически весь функционал клиента: оба бэкенда сериализации,
пагинацию, обработку ошибок и все группы ресурсов API.

Переменные окружения:
    KAITEN_DOMAIN          — поддомен компании в Kaiten (обязательно).
    KAITEN_TOKEN           — API-токен (обязательно).
    KAITEN_RUN_DESTRUCTIVE — "1", чтобы также прогнать раздел с
                              примерами, которые создают и удаляют
                              пространства, группы, справочники,
                              документы, автоматизации, итерации и
                              т. п. По умолчанию выключено, чтобы
                              обычный запуск примера не менял
                              структуру организации.

Скрипт создаёт две тестовые карточки в первой найденной доске,
чтобы показать саб-ресурсы карточки (комментарии, теги, чек-листы,
файлы, блокировки, связи между карточками и т. д.), и удаляет их в
конце — даже при ошибке в середине демонстрации.

Не все вызовы гарантированно что-то найдут в конкретном аккаунте
(например, кастомное свойство типа ``collective_score`` или
включённый доступ к restricted-access-файлам) — такие блоки просто
печатают, что пропущены, вместо падения.
"""

from __future__ import annotations

import asyncio
import os

from aiokaiten import AsyncKaiten, KaitenAPIError, KaitenNotFoundError
from aiokaiten.models import (
    AutomationCreate,
    Board,
    CardBlockerCategoryCreate,
    CardBlockerCreate,
    CardChecklistCreate,
    CardChecklistItemCreate,
    CardChecklistItemUpdate,
    CardCommentCreate,
    CardCreate,
    CardExternalLinkCreate,
    CardTagCreate,
    CardTimeLogCreate,
    CardType,
    CardTypeCreate,
    CardUpdate,
    Column,
    CustomDirectoryCreate,
    CustomDirectoryFieldCreate,
    CustomDirectoryRecordCreate,
    DocumentCreate,
    DocumentGroupCreate,
    GroupCreate,
    IterationCreate,
    RestrictedAccessFileUpdate,
    Space,
    SpaceTemplateChecklistCreate,
    TagCreate,
    UserRoleCreate,
)

RUN_DESTRUCTIVE = os.environ.get("KAITEN_RUN_DESTRUCTIVE") == "1"


def _section(title: str) -> None:
    print(f"\n=== {title} ===")


async def demo_backends() -> None:
    """Модели одни и те же независимо от бэкенда — меняется только
    то, чем они валидируются/сериализуются под капотом."""
    _section("Бэкенды сериализации (pydantic и marshmallow)")
    domain = os.environ["KAITEN_DOMAIN"]
    token = os.environ["KAITEN_TOKEN"]

    for backend in ("pydantic", "marshmallow"):
        try:
            async with AsyncKaiten(
                domain=domain, token=token, backend=backend
            ) as kaiten:
                me = await kaiten.users.me()
                print(
                    f"[{backend}] {type(me).__name__} из "
                    f"{type(me).__module__}: {me.full_name}"
                )
        except ImportError as exc:
            # backend="marshmallow" требует
            # `pip install aiokaiten[marshmallow]`.
            print(f"[{backend}] пропущено: {exc}")


async def demo_users(kaiten: AsyncKaiten) -> None:
    _section("Пользователи и роли")
    me = await kaiten.users.me()
    print(f"я: {me.full_name} ({me.email}), id={me.id}")

    users = await kaiten.users.list(limit=5)
    print(
        f"первые {len(users)} пользователей компании: "
        f"{[u.full_name for u in users]}"
    )

    total = 0
    async for _ in kaiten.users.iter_all():
        total += 1
    print(f"всего активных пользователей (через iter_all): {total}")

    company_users = await kaiten.users.company.list(limit=5)
    print(f"пользователей компании (включая виртуальных): {len(company_users)}")

    roles = await kaiten.users.roles.list()
    print(f"кастомных ролей: {[r.name for r in roles]}")


async def demo_spaces_and_boards(
    kaiten: AsyncKaiten,
) -> tuple[Space | None, Board | None]:
    _section("Пространства и доски")
    spaces = await kaiten.spaces.list()
    for space in spaces:
        print(f"  space: {space.id} {space.title}")
    if not spaces:
        print("  нет доступных пространств")
        return None, None

    first_space = await kaiten.spaces.get(spaces[0].id)

    space_users = await kaiten.spaces.users.list(first_space.id)
    print(f"  участников пространства {first_space.title}: {len(space_users)}")

    boards = await kaiten.boards.list_for_space(first_space.id)
    for board in boards:
        print(f"  board: {board.id} {board.title}")
    if not boards:
        print("  нет досок в первом пространстве")
        return first_space, None

    first_board = await kaiten.boards.get(boards[0].id)
    # Тот же результат можно получить эндпоинтом, привязанным
    # к пространству:
    await kaiten.boards.get_for_space(first_space.id, first_board.id)
    print(
        f"  доска {first_board.id}: {first_board.title} "
        f"(колонок: {len(first_board.columns)}, "
        f"дорожек: {len(first_board.lanes)})"
    )
    return first_space, first_board


async def demo_columns_lanes_subcolumns(
    kaiten: AsyncKaiten, board: Board
) -> None:
    _section("Колонки, дорожки и подколонки")
    columns = await kaiten.boards.columns.list(board.id)
    for column in columns:
        print(f"  column: {column.id} {column.title}")

    lanes = await kaiten.boards.lanes.list(board.id)
    for lane in lanes:
        print(f"  lane: {lane.id} {lane.title}")

    if columns:
        subcolumns = await kaiten.boards.columns.subcolumns.list(columns[0].id)
        print(f"  подколонок в «{columns[0].title}»: {len(subcolumns)}")


async def demo_card_types_and_tags(kaiten: AsyncKaiten) -> CardType | None:
    _section("Типы карточек и теги")
    card_types = await kaiten.cards.types.list()
    for ct in card_types:
        print(f"  card type: {ct.id} {ct.letter} {ct.name}")

    if card_types:
        tree_entities = await kaiten.cards.types.tree_entities.list(
            card_types[0].id
        )
        print(
            f"  сущностей видимости у «{card_types[0].name}»: "
            f"{len(tree_entities)}"
        )

    tags = await kaiten.tags.list()
    print(f"  тегов в компании: {len(tags)}")

    return card_types[0] if card_types else None


async def demo_custom_properties(kaiten: AsyncKaiten) -> None:
    _section("Пользовательские свойства")
    properties = await kaiten.custom_properties.list()
    for prop in properties:
        print(f"  property: {prop.id} {prop.name} ({prop.type})")

    by_type = {p.type: p for p in properties}

    if select_prop := by_type.get("select"):
        select_values = await kaiten.custom_properties.select_values.list(
            select_prop.id
        )
        print(f"  select-значений у «{select_prop.name}»: {len(select_values)}")

    if catalog_prop := by_type.get("catalog"):
        catalog_values = await kaiten.custom_properties.catalog_values.list(
            catalog_prop.id
        )
        print(
            f"  catalog-значений у «{catalog_prop.name}»: {len(catalog_values)}"
        )

    if properties:
        tree_entities = await kaiten.custom_properties.tree_entities.list(
            properties[0].id
        )
        print(f"  сущностей дерева видимости: {len(tree_entities)}")


async def demo_custom_directories(kaiten: AsyncKaiten) -> None:
    _section("Пользовательские справочники (BETA)")
    directories = await kaiten.custom_directories.list(include_fields=True)
    for directory in directories:
        print(
            f"  directory: {directory.id} {directory.name} "
            f"(полей: {len(directory.fields)})"
        )

    if not directories:
        print("  справочников нет")
        return

    directory = directories[0]
    fields = await kaiten.custom_directories.fields.list(directory.id)
    print(f"  полей: {len(fields)}")

    records = await kaiten.custom_directories.records.list(
        directory.id, limit=5
    )
    print(f"  записей (первые 5): {len(records)}")
    if records:
        linked_cards = await kaiten.custom_directories.records.linked_cards(
            directory.id, records[0].id
        )
        print(
            f"  карточек, привязанных к записи {records[0].id}: "
            f"{len(linked_cards)}"
        )


async def demo_groups(kaiten: AsyncKaiten) -> None:
    _section("Группы")
    groups = await kaiten.groups.list()
    for group in groups:
        print(f"  group: {group.uid} {group.name}")

    if not groups:
        print("  групп нет")
        return

    group = groups[0]
    entities = await kaiten.groups.entities.list(group.uid)
    print(f"  сущностей (пространств/документов) в группе: {len(entities)}")
    users = await kaiten.groups.users.list(group.uid)
    print(f"  пользователей в группе: {len(users)}")
    admins = await kaiten.groups.admins.list(group.uid)
    print(f"  админов группы: {len(admins)}")


async def demo_documents(kaiten: AsyncKaiten) -> None:
    _section("Документы")
    groups = await kaiten.documents.groups.list()
    for g in groups:
        print(f"  document group: {g.uid} {g.title}")

    documents = await kaiten.documents.list()
    for d in documents:
        print(f"  document: {d.uid} {d.title}")

    schema = await kaiten.documents.schemas.get()  # "latest" по умолчанию
    print(f"  актуальная схема данных документа: {type(schema).__name__}")


async def demo_misc_reads(kaiten: AsyncKaiten) -> None:
    _section("Разное (только чтение)")
    services = await kaiten.service_desk_services.list()
    print(f"  сервисов service desk: {len(services)}")

    roles = await kaiten.tree_entity_roles.list()
    print(f"  ролей дерева доступа: {len(roles)}")

    entities = await kaiten.tree_entities.list(limit=5)
    print(f"  сущностей дерева (первые 5): {len(entities)}")

    audit_events = await kaiten.audit_logs.list(limit=5)
    print(f"  событий аудит-лога (последние 5): {len(audit_events)}")


async def demo_automations_and_sprints(
    kaiten: AsyncKaiten, space: Space
) -> None:
    _section("Автоматизации и спринты")
    automations = await kaiten.spaces.automations.list(space.id)
    print(f"  автоматизаций в «{space.title}»: {len(automations)}")

    sprints = await kaiten.sprints.list(limit=5)
    print(f"  спринтов (первые 5): {len(sprints)}")
    if sprints:
        summary = await kaiten.sprints.get(sprints[0].id)
        print(
            f"  сводка по спринту {summary.id}: committed={summary.committed}"
        )


async def demo_pagination(kaiten: AsyncKaiten, board: Board) -> None:
    _section("Пагинация: .list() vs .iter_all()")
    first_page = await kaiten.cards.list(board_id=board.id, limit=5)
    print(f"  первая страница карточек доски: {len(first_page)}")

    total = 0
    async for _ in kaiten.cards.iter_all(board_id=board.id, page_size=50):
        total += 1
    print(f"  всего карточек на доске (iter_all по всем страницам): {total}")


async def demo_error_handling(kaiten: AsyncKaiten) -> None:
    _section("Обработка ошибок")
    missing_card_id = 2**31 - 1
    try:
        await kaiten.cards.get(missing_card_id)
    except KaitenNotFoundError:
        print(
            f"  KaitenNotFoundError поймана для несуществующей "
            f"карточки {missing_card_id}"
        )
    except KaitenAPIError as exc:
        # Ловить можно и обобщённо — вся иерархия наследуется
        # от KaitenAPIError.
        print(f"  KaitenAPIError: {exc.status_code} {exc.payload}")


async def demo_card_lifecycle(
    kaiten: AsyncKaiten, board: Board, columns: list[Column]
) -> None:
    _section("Полный жизненный цикл карточки и её саб-ресурсов")
    me = await kaiten.users.me()

    card = await kaiten.cards.create(
        CardCreate(
            title="aiokaiten demo card",
            board_id=board.id,
            description="Создано examples/basic.py",
        )
    )
    child_card = await kaiten.cards.create(
        CardCreate(title="aiokaiten demo child card", board_id=board.id)
    )
    print(f"  создана карточка {card.id} и дочерняя карточка {child_card.id}")

    try:
        card = await kaiten.cards.update(
            card.id, CardUpdate(description="Обновлено examples/basic.py")
        )
        print(f"  обновлена: {card.description}")

        if columns:
            card = await kaiten.cards.move(card.id, column_id=columns[0].id)
            print(f"  перемещена в колонку {columns[0].id}")

        history = await kaiten.cards.location_history(card.id)
        baselines = await kaiten.cards.baselines(card.id)
        print(
            f"  история перемещений: {len(history)}, "
            f"baseline'ов: {len(baselines)}"
        )

        comment = await kaiten.cards.comments.add(
            card.id, CardCommentCreate(text="Комментарий из примера")
        )
        await kaiten.cards.comments.list(card.id)
        print(f"  добавлен комментарий {comment.id}")

        tag = await kaiten.cards.tags.add(
            card.id, CardTagCreate(name="aiokaiten-demo")
        )
        await kaiten.cards.tags.list(card.id)
        print(f"  добавлен тег «{tag.name}»")

        await kaiten.cards.members.add(card.id, user_id=me.id)
        members = await kaiten.cards.members.list(card.id)
        await kaiten.cards.members.update_role(card.id, me.id, type=2)
        print(f"  участники карточки: {[m.id for m in members]}")

        checklist = await kaiten.cards.checklists.add(
            card.id, CardChecklistCreate(name="Чек-лист из примера")
        )
        item = await kaiten.cards.checklists.items.add(
            card.id, checklist.id, CardChecklistItemCreate(text="Первый пункт")
        )
        await kaiten.cards.checklists.items.update(
            card.id,
            checklist.id,
            item.id,
            CardChecklistItemUpdate(checked=True),
        )
        checklist = await kaiten.cards.checklists.get(card.id, checklist.id)
        cards_with_checklist = await kaiten.checklists.cards(
            checklist.id, only_shared_cards=False
        )
        print(
            f"  чек-лист «{checklist.name}»: "
            f"{len(checklist.items or [])} пункт(ов) "
            f"на {len(cards_with_checklist)} карточке(ах)"
        )

        link = await kaiten.cards.external_links.add(
            card.id,
            CardExternalLinkCreate(
                url="https://example.com", description="ссылка из примера"
            ),
        )
        await kaiten.cards.external_links.list(card.id)
        print(f"  добавлена внешняя ссылка {link.id}")

        time_log = await kaiten.cards.time_logs.add(
            card.id,
            CardTimeLogCreate(role_id=-1, time_spent=30, for_date="2024-01-01"),
        )
        await kaiten.cards.time_logs.list(card.id)
        print(f"  залогировано времени: {time_log.time_spent} мин")

        blocker = await kaiten.cards.blockers.block(
            card.id, CardBlockerCreate(reason="Демонстрация блокировки")
        )
        categories = await kaiten.cards.blockers.categories.list()
        if categories:
            await kaiten.cards.blockers.categories.add(
                blocker.id, CardBlockerCategoryCreate(name=categories[0].name)
            )
        await kaiten.cards.blockers.users.add(blocker.id, me.id)
        blocked_for_me = (
            await kaiten.cards.blockers.users.list_for_current_user()
        )
        print(
            f"  карточка заблокирована (blocker {blocker.id}); "
            f"заблокировано у меня: {len(blocked_for_me.blocked_cards)}"
        )
        await kaiten.cards.blockers.users.remove(blocker.id, me.id)
        await kaiten.cards.blockers.delete(card.id, blocker.id)

        await kaiten.cards.children.add(card.id, child_card.id)
        children = await kaiten.cards.children.list(card.id)
        print(f"  дочерних карточек: {len(children)}")
        await kaiten.cards.children.remove(card.id, child_card.id)

        allowed_users = await kaiten.cards.allowed_users.list(card.id, limit=5)
        print(
            f"  пользователей, которым можно назначить карточку "
            f"(первые 5): {len(allowed_users)}"
        )

        sla = await kaiten.cards.sla.get(card.id)
        print(f"  SLA-правил на карточке: {len(sla.calendars)}")

        recipient = await kaiten.cards.service_desk_recipients.add(
            card.id, email="demo@example.com"
        )
        await kaiten.cards.service_desk_recipients.remove(
            card.id, recipient.email
        )

        file = await kaiten.cards.files.attach(
            card.id,
            filename="demo.txt",
            content=b"aiokaiten demo file",
            content_type="text/plain",
        )
        await kaiten.cards.files.update(card.id, file.id, card_cover=False)
        await kaiten.cards.files.detach(card.id, file.id)
        print(f"  файл {file.id} прикреплён и откреплён")

        try:
            if card.uid is None:
                raise KaitenAPIError(0, None, "API не вернул uid карточки")
            restricted = await kaiten.cards.restricted_files.attach(
                card.uid,
                filename="demo.txt",
                content=b"restricted demo",
                content_type="text/plain",
            )
            url = await kaiten.cards.restricted_files.get_content_url(
                card.uid, restricted.id
            )
            await kaiten.cards.restricted_files.update(
                card.uid,
                restricted.id,
                RestrictedAccessFileUpdate(card_cover=False),
            )
            await kaiten.cards.restricted_files.delete(card.uid, restricted.id)
            print(f"  restricted-access файл: {url}")
        except KaitenAPIError as exc:
            print(
                f"  restricted-access файлы недоступны в этом "
                f"аккаунте: {exc.status_code}"
            )

        # Массовое обновление (`kaiten.cards.batch_update`) не
        # показано в исполняемом виде: фильтр CardBatchUpdateFilter
        # скоупится только по board_id/column_id/lane_id/owner_id/
        # type_id/condition — то есть затронет ВСЕ карточки,
        # подходящие под фильтр, а не только тестовую. Пример
        # вызова:
        #
        #   from aiokaiten.models import CardBatchUpdate
        #   job = await kaiten.cards.batch_update(
        #       CardBatchUpdate(
        #           attributes={"asap": True},
        #           column_id=columns[0].id,
        #       )
        #   )
    finally:
        await kaiten.cards.delete(child_card.id)
        await kaiten.cards.delete(card.id)
        print(f"  удалены демо-карточки {card.id} и {child_card.id}")


async def demo_destructive_examples(kaiten: AsyncKaiten, space: Space) -> None:
    """Полные CRUD-циклы для сущностей уровня компании/пространства.
    Гоняются только при ``KAITEN_RUN_DESTRUCTIVE=1``, так как
    создают и удаляют реальные объекты организации."""
    _section("Деструктивные примеры (создание/удаление)")

    tag = await kaiten.tags.create(TagCreate(name="aiokaiten-demo-tag"))
    print(f"  создан тег {tag.id}")

    card_type = await kaiten.cards.types.create(
        CardTypeCreate(letter="D", name="aiokaiten demo", color=2)
    )
    await kaiten.cards.types.delete(card_type.id, replace_type_id=card_type.id)
    print(f"  создан и удалён тип карточки {card_type.id}")

    role = await kaiten.users.roles.create(
        UserRoleCreate(name="aiokaiten-demo-role")
    )
    await kaiten.users.roles.delete(role.id, replace_role_id=role.id)
    print(f"  создана и удалена роль {role.id}")

    group = await kaiten.groups.create(GroupCreate(name="aiokaiten-demo-group"))
    await kaiten.groups.delete(group.uid)
    print(f"  создана и удалена группа {group.uid}")

    directory = await kaiten.custom_directories.create(
        CustomDirectoryCreate(name="aiokaiten-demo-directory")
    )
    field = await kaiten.custom_directories.fields.create(
        directory.id, CustomDirectoryFieldCreate(name="Значение", type="string")
    )
    await kaiten.custom_directories.records.create(
        directory.id, CustomDirectoryRecordCreate(values={field.id: "demo"})
    )
    await kaiten.custom_directories.delete(directory.id)
    print(f"  создан и удалён справочник {directory.id}")

    doc_group = await kaiten.documents.groups.create(
        DocumentGroupCreate(title="aiokaiten-demo-doc-group")
    )
    document = await kaiten.documents.create(
        DocumentCreate(
            title="aiokaiten demo doc",
            sort_order=1.0,
            parent_entity_uid=doc_group.uid,
        )
    )
    await kaiten.documents.delete(document.uid)
    await kaiten.documents.groups.delete(doc_group.uid)
    print(f"  создан и удалён документ {document.uid} в группе {doc_group.uid}")

    automation = await kaiten.spaces.automations.create(
        space.id,
        AutomationCreate(
            name="aiokaiten-demo-automation",
            type="on_action",
            trigger={"type": "card_created"},
            actions=[],
        ),
    )
    await kaiten.spaces.automations.delete(space.id, automation.id)
    print(f"  создана и удалена автоматизация {automation.id}")

    if space.uid:
        checklist_template = await kaiten.spaces.template_checklists.create(
            space.uid,
            SpaceTemplateChecklistCreate(name="aiokaiten-demo-template"),
        )
        await kaiten.spaces.template_checklists.delete(
            space.uid, checklist_template.uid
        )
        print(f"  создан и удалён шаблон чек-листа {checklist_template.uid}")

        iteration = await kaiten.spaces.iterations.create(
            space.uid, IterationCreate(title="aiokaiten-demo-iteration")
        )
        await kaiten.spaces.iterations.delete(space.uid, iteration.id)
        print(f"  создана и удалена итерация {iteration.id}")
    else:
        print("  пропущены шаблон чек-листа и итерация: у пространства нет uid")


async def main() -> None:
    await demo_backends()

    domain = os.environ["KAITEN_DOMAIN"]
    token = os.environ["KAITEN_TOKEN"]

    async with AsyncKaiten(domain=domain, token=token) as kaiten:
        await demo_users(kaiten)

        space, board = await demo_spaces_and_boards(kaiten)

        if board is not None:
            await demo_columns_lanes_subcolumns(kaiten, board)

        await demo_card_types_and_tags(kaiten)
        await demo_custom_properties(kaiten)
        await demo_custom_directories(kaiten)
        await demo_groups(kaiten)
        await demo_documents(kaiten)
        await demo_misc_reads(kaiten)

        if space is not None:
            await demo_automations_and_sprints(kaiten, space)

        if board is not None:
            await demo_pagination(kaiten, board)
            columns = await kaiten.boards.columns.list(board.id)
            await demo_card_lifecycle(kaiten, board, columns)

        await demo_error_handling(kaiten)

        if RUN_DESTRUCTIVE and space is not None:
            try:
                await demo_destructive_examples(kaiten, space)
            except KaitenAPIError as exc:
                print(
                    f"  раздел с деструктивными примерами "
                    f"пропущен: {exc.status_code} {exc.payload}"
                )


if __name__ == "__main__":
    asyncio.run(main())
